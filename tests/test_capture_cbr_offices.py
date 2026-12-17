"""Offline integrity, extraction and Git-effect tests for the CBR offices series."""
from __future__ import annotations

import contextlib
from datetime import datetime, timedelta, timezone
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import capture_cbr_offices as m

FIXTURES = Path(__file__).parent / "fixtures" / "cbr-offices"
BASIC = (FIXTURES / "basic.html").read_text(encoding="utf-8")
GROUPED = (FIXTURES / "grouped-header.html").read_text(encoding="utf-8")


def sample():
    rows, physical = m.extract_records(BASIC)
    return rows, physical, m.serialize_csv(rows)


def cmd(path, *args):
    return subprocess.run(["git", "-C", str(path), *args],
                          check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout.decode().strip()


@contextlib.contextmanager
def cwd(path):
    old = Path.cwd()
    os.chdir(path)
    try:
        yield
    finally:
        os.chdir(old)


class ExtractionTests(unittest.TestCase):
    def test_overspanning_full_width_section(self):
        html = BASIC.replace('colspan="7"', 'colspan="10"')
        records, n = m.extract_records(html)
        self.assertEqual((n, len(records)), (2, 3))
        self.assertEqual(records[1][1], "Центральный федеральный округ")
        self.assertEqual(records[2][1], "-")
        self.assertEqual(m.validate_csv_bytes(m.serialize_csv(records)), (2, 8))

    def test_seven_source_columns_and_blank_zero_dash(self):
        records, n, data = sample()
        self.assertEqual((n, len(records)), (2, 3))
        self.assertEqual(len(records[0]), 9)
        self.assertEqual(records[0], (
            "source_row", "section_label", "Регион", "Наименование КО", "Рег. № КО",
            "Головные офисы", "Филиалы", "Допофисы", "Всего подразделений"))
        self.assertEqual(records[1], (
            "3", "Центральный федеральный округ", "Белгородская область",
            'АО "Россельхозбанк"', "3349", "", "1", "18", "19"))
        self.assertEqual(records[2], (
            "5", "-", "Новый регион", 'Банк "Кот, и Ко"', "0007", "0", "—", "", "1"))
        self.assertEqual(m.validate_csv_bytes(data), (2, 8))
        self.assertEqual(data, m.serialize_csv(m.extract_records(BASIC)[0]))

    def test_grouped_header_and_rowspan(self):
        records, n = m.extract_records(GROUPED)
        self.assertEqual((n, len(records)), (2, 3))
        self.assertEqual(records[0][5], "Подразделения / Филиалы")
        self.assertEqual(records[1][1], "Тестовый федеральный округ")
        self.assertEqual(records[2][2], "Тестовый регион")
        self.assertEqual(m.validate_csv_bytes(m.serialize_csv(records)), (2, 4))

    def test_new_indicator_without_schema_reconfiguration(self):
        html = BASIC.replace("<th>Допофисы</th>", "<th>Иные подразделения</th><th>Допофисы</th>")
        html = html.replace('colspan="7"', 'colspan="8"')
        html = html.replace('<td>3349</td><td></td><td>1</td><td>18</td><td>19</td>',
                            '<td>3349</td><td></td><td>1</td><td>5</td><td>18</td><td>19</td>')
        html = html.replace('<td>0007</td><td>0</td><td>—</td><td></td><td>1</td>',
                            '<td>0007</td><td>0</td><td>—</td><td>6</td><td></td><td>1</td>')
        r, n = m.extract_records(html)
        self.assertEqual((n, len(r)), (2, 3))
        self.assertEqual(r[0][7], "Иные подразделения")
        self.assertEqual(r[1][7], "5")
        self.assertEqual(m.validate_csv_bytes(m.serialize_csv(r)), (2, 10))

    def test_unfamiliar_section_and_region_kept(self):
        r, _ = m.extract_records(BASIC.replace("Новый регион", "Новый субъект Z")
                                 .replace("Центральный федеральный округ", "Неизвестный федеральный округ"))
        self.assertEqual(r[1][1], "Неизвестный федеральный округ")
        self.assertEqual(r[2][2], "Новый субъект Z")

    def test_unsafe_looking_bank_is_only_text(self):
        r, _ = m.extract_records(BASIC.replace("Банк &quot;Кот, и Ко&quot;", "=HYPERLINK(&quot;evil&quot;)"))
        self.assertEqual(r[2][3], '=HYPERLINK("evil")')

    def test_unexpected_full_width_note_cannot_become_section(self):
        html = BASIC.replace("Центральный федеральный округ", "ИТОГО / ПОЯСНЕНИЕ")
        with self.assertRaisesRegex(m.CaptureError, "SOURCE_SECTION_UNRECOGNIZED"):
            m.extract_records(html)

    def test_data_without_a_territorial_section_is_rejected(self):
        html = BASIC.replace('<tr><td colspan="7">Центральный федеральный округ</td></tr>', '')
        with self.assertRaisesRegex(m.CaptureError, "SOURCE_SECTION_MISSING"):
            m.extract_records(html)

    def test_missing_and_duplicate_table_fail(self):
        for html in ("<table><tr><td>missing</td></tr></table>" + m.KNOWN_CONTEXT,
                     BASIC.replace('</body>', '<table id="cstat">' +
                                   BASIC.split('<table id="cstat">', 1)[1].split('</table>', 1)[0] +
                                   '</table></body>')):
            with self.assertRaises(m.CaptureError):
                m.extract_records(html)

    def test_unknown_significant_row_fail(self):
        html = BASIC.replace("</tbody>", "<tr><td>ИТОГО</td><td>10</td></tr></tbody>")
        with self.assertRaises(m.CaptureError):
            m.extract_records(html)

    def test_bad_span_fail(self):
        for token in ('colspan="6"', 'colspan="0"', 'colspan="xyz"'):
            with self.assertRaises(m.CaptureError):
                m.extract_records(BASIC.replace('colspan="7"', token))

    def test_script_cannot_supply_context_note(self):
        disguised = BASIC.replace("<p>" + m.KNOWN_CONTEXT + "</p>",
                                  "<script>" + m.KNOWN_CONTEXT + "</script>")
        with self.assertRaisesRegex(m.CaptureError, "SOURCE_CONTEXT_CHANGED"):
            m.extract_records(disguised)

    def test_ambiguous_context_fail(self):
        with self.assertRaisesRegex(m.CaptureError, "SOURCE_CONTEXT_CHANGED"):
            m.extract_records(BASIC.replace("(ОКЭР).", "(UNKNOWN)."))

    def test_control_char_fail(self):
        with self.assertRaisesRegex(m.CaptureError, "SOURCE_CONTROL_CHARACTER"):
            m.extract_records(BASIC.replace("Россельхозбанк", "Bad\x1b[31m"))

class CsvAndBoundaryTests(unittest.TestCase):
    def test_schedule_context_allowed_and_temporary_push_revoked(self):
        sha = "a" * 40
        environment = {
            "GITHUB_REPOSITORY": m.REPO,
            "EXPECTED_REPOSITORY": m.REPO,
            "GITHUB_REF": "refs/heads/main",
            "GITHUB_EVENT_NAME": "schedule",
            "GITHUB_EVENT_REPOSITORY_PRIVATE": "false",
            "GITHUB_SHA": sha,
            "EXPECTED_CODE_COMMIT": sha,
        }
        with patch.dict(os.environ, environment, clear=True):
            self.assertEqual(m.verify_environment(), sha)
            os.environ["GITHUB_EVENT_NAME"] = "push"
            with self.assertRaisesRegex(m.CaptureError, "PUBLISH_CONTEXT_NOT_ALLOWED"):
                m.verify_environment()
            os.environ["GITHUB_EVENT_NAME"] = "workflow_dispatch"
            self.assertEqual(m.verify_environment(), sha)
            os.environ["GITHUB_EVENT_REPOSITORY_PRIVATE"] = "true"
            with self.assertRaisesRegex(m.CaptureError, "PUBLISH_CONTEXT_NOT_ALLOWED"):
                m.verify_environment()

    def test_malformed_wide_csv_rejected(self):
        _, _, valid = sample()
        invalid = [valid.replace(b"\n", b"\r\n"),
                   valid.replace("Регион".encode(), b"wrong", 1),
                   valid.replace(b"3349", b"", 1),
                   valid.replace(b"\n3,", b"\n0,", 1),
                   valid.replace(b"\n5,", b"\n3,", 1),
                   valid + b"junk\n"]
        for value in invalid:
            with self.subTest(value=value[:90]):
                with self.assertRaises(m.CaptureError):
                    m.validate_csv_bytes(value)

    def test_old_long_format_rejected(self):
        old = b"source_row,section_label,region,organization_name,registration_number,indicator_column,indicator_name,raw_value,value_state\n3,one,two,three,3349,4,indicator,1,present\n"
        with self.assertRaisesRegex(m.CaptureError, "CSV_HEADER_INVALID"):
            m.validate_csv_bytes(old)

    def test_wide_duplicate_and_extra_cell_rejected(self):
        records, _, _ = sample()
        duplicate = list(records)
        duplicate[2] = ("3",) + duplicate[2][1:]
        with self.assertRaisesRegex(m.CaptureError, "CSV_ORDER_INVALID"):
            m.validate_csv_bytes(m.serialize_csv(duplicate))
        duplicate_header = list(records)
        duplicate_header[0] = duplicate_header[0][:-1] + ("Допофисы",)
        with self.assertRaisesRegex(m.CaptureError, "CSV_HEADER_INVALID"):
            m.validate_csv_bytes(m.serialize_csv(duplicate_header))
        malformed = list(records)
        malformed[1] = malformed[1] + ("extra",)
        with self.assertRaisesRegex(m.CaptureError, "CSV_COLUMN_COUNT"):
            m.validate_csv_bytes(m.serialize_csv(malformed))

    def test_utc3_new_year_uses_capture_instant(self):
        self.assertEqual(m.TZ.utcoffset(None), timedelta(hours=3))
        self.assertEqual(m.filename_for(datetime(2026, 12, 31, 20, 59, tzinfo=timezone.utc)),
                         "2026-12-31_OFFICES.csv")
        self.assertEqual(m.filename_for(datetime(2026, 12, 31, 21, 0, tzinfo=timezone.utc)),
                         "2027-01-01_OFFICES.csv")
        with self.assertRaises(m.CaptureError):
            m.file_date("2027-02-30_OFFICES.csv")
        with self.assertRaises(m.CaptureError):
            m.file_date("../../bad.csv")
        with self.assertRaisesRegex(m.CaptureError, "ARTIFACT_FILENAME_INVALID"):
            m.file_date("OFFICES_2026-11-09.csv")
        self.assertEqual(m.file_date("2026-11-09_OFFICES.csv").isoformat(),
                         "2026-11-09")

    def test_capture_outputs_only_csv_and_hash(self):
        _, _, data = sample()
        with tempfile.TemporaryDirectory() as d:
            directory = Path(d)
            output = directory / "output"
            output.mkdir()
            with patch.object(m, "fetch_source_html", return_value=(BASIC, datetime(2027, 1, 1, tzinfo=m.TZ))):
                target = m.capture(output, directory / "gh-output")
            self.assertEqual(target.name, "2027-01-01_OFFICES.csv")
            self.assertEqual(target.read_bytes(), data)
            self.assertEqual((directory / "gh-output").read_text(),
                             "csv_sha256=" + hashlib.sha256(data).hexdigest() + "\n")
            self.assertEqual(len(list(output.iterdir())), 1)

    def test_artifact_extra_symlink_and_corruption_rejected(self):
        _, _, data = sample()
        h = hashlib.sha256(data).hexdigest()
        with tempfile.TemporaryDirectory() as d:
            directory = Path(d)
            file = directory / "2026-11-09_OFFICES.csv"
            file.write_bytes(data)
            self.assertEqual(m.validate_artifact(directory, h)[1], data)
            with self.assertRaisesRegex(m.CaptureError, "ARTIFACT_HASH_MISMATCH"):
                m.validate_artifact(directory, "0" * 64)
            (directory / "extra").write_text("extra")
            with self.assertRaisesRegex(m.CaptureError, "ARTIFACT_FILE_COUNT"):
                m.validate_artifact(directory, h)
            (directory / "extra").unlink()
            file.unlink()
            file.symlink_to("/etc/hosts")
            with self.assertRaisesRegex(m.CaptureError, "ARTIFACT_FILE_TYPE"):
                m.validate_artifact(directory, h)

    def test_redirect_validation_never_allows_external_host(self):
        for u in ("http://www.cbr.ru/banking_sector/credit/cstat/",
                  "https://evil.test/banking_sector/credit/cstat/",
                  "https://127.0.0.1/banking_sector/credit/cstat/",
                  "https://www.cbr.ru@evil.test/banking_sector/credit/cstat/"):
            with self.assertRaisesRegex(m.CaptureError, "SOURCE_REDIRECT_REJECTED"):
                m.validate_url(u)
        m.validate_url(m.SOURCE_URL)

    def test_http_bad_mime_and_length(self):
        from email.message import Message
        class Response:
            status = 200
            def __init__(self, mime, length=None):
                self.headers = Message()
                self.headers["Content-Type"] = mime
                if length:
                    self.headers["Content-Length"] = length
            def __enter__(self): return self
            def __exit__(self, *x): return False
            def geturl(self): return m.SOURCE_URL
            def read(self, n): return b"html"[:n]
        for response, error in ((Response("application/json"), "SOURCE_MIME_INVALID"),
                                (Response("text/html", str(m.MAX_HTML + 1)), "SOURCE_SIZE_LIMIT"),
                                (Response("text/html", "9"), "SOURCE_TRUNCATED")):
            class Opener:
                def open(self, *args, **kwargs): return response
            with patch.object(m.urllib.request, "build_opener", return_value=Opener()):
                with self.assertRaisesRegex(m.CaptureError, error):
                    m.fetch_source_html()


class WorkflowContractTests(unittest.TestCase):
    def test_daily_capture_event_schema_does_not_regress(self):
        workflow = (Path(__file__).resolve().parents[1] / ".github" / "workflows" /
                    "capture-cbr-offices.yml").read_text(encoding="utf-8")
        self.assertIn("on:\n  workflow_dispatch:\n  schedule:\n", workflow)
        self.assertIn("- cron: '17 1 * * *'", workflow)
        self.assertNotIn("\n  push:", workflow)
        self.assertIn("permissions:\n  contents: read", workflow)
        self.assertIn("    permissions:\n      contents: write", workflow)

    def test_daily_monitor_has_independent_schedule(self):
        workflow = (Path(__file__).resolve().parents[1] / ".github" / "workflows" /
                    "check-cbr-offices.yml").read_text(encoding="utf-8")
        self.assertIn("on:\n  workflow_dispatch:\n  schedule:", workflow)
        self.assertIn("- cron: '17 9 * * *'", workflow)
        self.assertIn("permissions:\n  contents: read", workflow)
        self.assertNotIn("contents: write", workflow)


    def test_archive_uses_date_first_with_correct_year_and_no_legacy_names(self):
        directory = Path(__file__).resolve().parents[1] / m.CORPUS_ROOT
        for folder in directory.iterdir():
            if not folder.is_dir():
                continue
            with self.subTest(year=folder.name):
                self.assertRegex(folder.name, r"^[0-9]{4}$")
            for file in folder.iterdir():
                with self.subTest(file=file.name):
                    self.assertTrue(file.is_file())
                    if file.name.endswith("_OFFICES-REG.csv"):
                        self.assertRegex(file.name, r"^20\d\d-\d\d-01_OFFICES-REG\.csv$")
                        self.assertEqual(int(file.name[:4]), int(folder.name))
                    else:
                        self.assertEqual(m.file_date(file.name).year, int(folder.name))

    def test_all_workflows_follow_date_first_artifact_naming(self):
        repo = Path(__file__).resolve().parents[1]
        capture = (repo / ".github/workflows/capture-cbr-offices.yml").read_text(
            encoding="utf-8")
        monitor = (repo / ".github/workflows/check-cbr-offices.yml").read_text(
            encoding="utf-8")
        ci = (repo / ".github/workflows/validate-cbr-offices.yml").read_text(
            encoding="utf-8")
        self.assertEqual(m.CORPUS_ROOT, "data/records/russia/authorities/cbr/service-network")
        self.assertIn("scripts/corpus_paths.py", m.POLICY_PATHS)
        self.assertIn(m.CORPUS_ROOT + "/bank-offices.md", m.POLICY_PATHS)
        self.assertIn("--corpus-root " + m.CORPUS_ROOT, capture)
        self.assertIn(m.CORPUS_ROOT + "/${year}/${expected}_OFFICES.csv", monitor)
        self.assertEqual(ci.count("scripts/corpus_paths.py"), 2)
        self.assertEqual(ci.count(m.CORPUS_ROOT + "/*.md"), 2)
        self.assertIn("????-??-??_OFFICES.csv", capture)
        self.assertIn("????-??-??_OFFICES.csv", ci)
        self.assertIn("${expected}_OFFICES.csv", monitor)
        self.assertNotIn("OFFICES_*.csv", capture + ci)
        self.assertNotIn("/OFFICES_${expected}.csv", monitor)


class GitEffectTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        root = Path(self.temp.name)
        self.bare, self.work = root / "remote.git", root / "checkout"
        subprocess.run(["git", "init", "--bare", "--initial-branch=main", str(self.bare)],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["git", "clone", str(self.bare), str(self.work)],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        cmd(self.work, "config", "user.name", "test")
        cmd(self.work, "config", "user.email", "test@example.com")
        (self.work / "README.md").write_text("baseline")
        cmd(self.work, "add", "README.md")
        cmd(self.work, "commit", "-m", "baseline")
        cmd(self.work, "push", "origin", "HEAD:refs/heads/main")
        self.initial = cmd(self.work, "rev-parse", "HEAD")
        self.data = sample()[2]

    def publish(self, iso="2026-11-09", data=None, sha=None):
        with cwd(self.work):
            return m.publish_immutably(iso + "_OFFICES.csv",
                                         self.data if data is None else data,
                                         self.initial if sha is None else sha,
                                         self.work, strict_remote=False)

    def test_only_one_added_file_and_new_year(self):
        self.assertEqual(self.publish("2027-01-01"), "CREATED")
        relative = m.CORPUS_ROOT + "/2027/2027-01-01_OFFICES.csv"
        head = cmd(self.bare, "rev-parse", "refs/heads/main")
        self.assertEqual(cmd(self.bare, "diff-tree", "--no-commit-id", "--name-status", "-r", head),
                         "A\t" + relative)
        self.assertEqual((self.work / relative).read_bytes(), self.data)

    def test_same_day_idempotent_or_conflict(self):
        self.assertEqual(self.publish(), "CREATED")
        published = cmd(self.bare, "rev-parse", "refs/heads/main")
        cmd(self.work, "reset", "--hard", self.initial)
        self.assertEqual(self.publish(), "NOOP_ALREADY_PUBLISHED")
        with self.assertRaisesRegex(m.CaptureError, "SAME_DAY_CONFLICT"):
            self.publish(data=self.data.replace(b"3349", b"1234"))
        self.assertEqual(cmd(self.bare, "rev-parse", "refs/heads/main"), published)

    def test_unrelated_commit_allowed_and_retained(self):
        (self.work / "another.txt").write_text("unrelated historical upload")
        cmd(self.work, "add", "another.txt")
        cmd(self.work, "commit", "-m", "unrelated")
        cmd(self.work, "push", "origin", "HEAD:refs/heads/main")
        previous = cmd(self.bare, "rev-parse", "refs/heads/main")
        cmd(self.work, "reset", "--hard", self.initial)
        self.assertEqual(self.publish(), "CREATED")
        latest = cmd(self.bare, "rev-parse", "refs/heads/main")
        self.assertEqual(cmd(self.bare, "rev-parse", latest + "^"), previous)
        self.assertEqual(cmd(self.bare, "show", latest + ":another.txt"),
                         "unrelated historical upload")
        self.assertEqual(cmd(self.bare, "diff-tree", "--no-commit-id",
                             "--name-status", "-r", latest),
                         "A\t" + m.CORPUS_ROOT + "/2026/2026-11-09_OFFICES.csv")

    def test_historical_archive_added_while_capture_runs_is_untouched(self):
        relative = m.CORPUS_ROOT + "/2024/2024-08-13_OFFICES.csv"
        target = self.work / relative
        target.parent.mkdir(parents=True)
        target.write_bytes(self.data)
        cmd(self.work, "add", relative)
        cmd(self.work, "commit", "-m", "manual historical snapshot import")
        cmd(self.work, "push", "origin", "HEAD:refs/heads/main")
        cmd(self.work, "reset", "--hard", self.initial)
        self.assertEqual(self.publish(), "CREATED")
        latest = cmd(self.bare, "rev-parse", "refs/heads/main")
        preserved = subprocess.run(["git", "-C", str(self.bare),
                                    "show", latest + ":" + relative],
                                   check=True, capture_output=True).stdout
        self.assertEqual(preserved, self.data)

    def test_executable_policy_change_blocks_old_capture(self):
        f = self.work / "scripts" / "capture_cbr_offices.py"
        f.parent.mkdir(parents=True)
        f.write_text("changed policy")
        cmd(self.work, "add", "scripts/capture_cbr_offices.py")
        cmd(self.work, "commit", "-m", "change policy")
        cmd(self.work, "push", "origin", "HEAD:refs/heads/main")
        cmd(self.work, "reset", "--hard", self.initial)
        with self.assertRaisesRegex(m.CaptureError, "POLICY_GENERATION_CHANGED"):
            self.publish()

    def test_race_unrelated_commit_retries_and_preserves_parent(self):
        racing = Path(self.temp.name) / "concurrent"
        subprocess.run(["git", "clone", str(self.bare), str(racing)],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        cmd(racing, "config", "user.name", "other")
        cmd(racing, "config", "user.email", "other@example.com")
        real_git = m.git
        raced = False

        def git_with_race(*args, **kwargs):
            nonlocal raced
            if args and args[0] == "push" and not raced:
                raced = True
                (racing / "other.txt").write_text("other data")
                cmd(racing, "add", "other.txt")
                cmd(racing, "commit", "-m", "unrelated race")
                cmd(racing, "push", "origin", "HEAD:refs/heads/main")
            return real_git(*args, **kwargs)

        with patch.object(m, "git", side_effect=git_with_race):
            self.assertEqual(self.publish(), "CREATED")
        self.assertTrue(raced)
        latest = cmd(self.bare, "rev-parse", "refs/heads/main")
        self.assertEqual(cmd(self.bare, "show", latest + ":other.txt"), "other data")

    def test_race_same_date_conflict_fails_closed(self):
        racing = Path(self.temp.name) / "concurrent"
        subprocess.run(["git", "clone", str(self.bare), str(racing)],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        cmd(racing, "config", "user.name", "other")
        cmd(racing, "config", "user.email", "other@example.com")
        real_git = m.git
        raced = False
        relative = m.CORPUS_ROOT + "/2026/2026-11-09_OFFICES.csv"
        different = self.data.replace(b"3349", b"1234")

        def git_with_race(*args, **kwargs):
            nonlocal raced
            if args and args[0] == "push" and not raced:
                raced = True
                target = racing / relative
                target.parent.mkdir(parents=True)
                target.write_bytes(different)
                cmd(racing, "add", relative)
                cmd(racing, "commit", "-m", "same-date race")
                cmd(racing, "push", "origin", "HEAD:refs/heads/main")
            return real_git(*args, **kwargs)

        with patch.object(m, "git", side_effect=git_with_race):
            with self.assertRaisesRegex(m.CaptureError, "SAME_DAY_CONFLICT"):
                self.publish()
        latest = cmd(self.bare, "rev-parse", "refs/heads/main")
        self.assertEqual(subprocess.run(["git", "-C", str(self.bare),
                                         "show", latest + ":" + relative],
                                        capture_output=True, check=True).stdout, different)

    def test_checkout_sha_dirty_tree_and_wrong_root_rejected(self):
        with self.assertRaisesRegex(m.CaptureError, "PUBLISH_CODE_COMMIT_MISMATCH"):
            self.publish(sha="0" * 40)
        (self.work / "untracked").write_text("untrusted")
        with self.assertRaisesRegex(m.CaptureError, "PUBLISH_WORKTREE_DIRTY"):
            self.publish()
        (self.work / "untracked").unlink()
        with cwd(self.work):
            with self.assertRaisesRegex(m.CaptureError, "PUBLISH_ROOT_INVALID"):
                m.publish_immutably("2026-11-09_OFFICES.csv", self.data,
                                    self.initial, self.work, "../../x", strict_remote=False)


if __name__ == "__main__":
    unittest.main()
