#!/usr/bin/env python3
"""Historical FNS 1-YUR source archive adapter; source-faithful from 2012.

Historical indicators are selected by documented published column captions,
NOT by assuming that the modern 1/8/12 numbering applied in older editions.
The exact source indicator number remains in each resulting cNN_XXXX column.
"""
from __future__ import annotations
import csv
from datetime import date
import hashlib
from html.parser import HTMLParser
import io
import json
from pathlib import Path
import re
import subprocess
import tempfile
import zipfile
from urllib.parse import urljoin, urlsplit
from urllib.request import Request, HTTPRedirectHandler, build_opener
from urllib.error import HTTPError, URLError
import time

if __package__:
    from . import capture_fns_1yur as modern
else:
    import capture_fns_1yur as modern

MIN_DATE = date(2012, 1, 1)
YEAR_PAGES = {
    2012: "4171842", 2013: "4161934", 2014: "4558837", 2015: "5404042",
    2016: "5953348", 2017: "6427754", 2018: "7243238", 2019: "8376083",
    2020: "9558929", 2021: "10553558", 2022: "11892431", 2023: "13134463",
    2024: "14414858", 2025: "15764462", 2026: "16601803",
}
BASE = "https://www.nalog.gov.ru/rn77/related_activities/statistics_and_analytics/forms/"
PATHS = (
    "/files/docs/gosreg/",
    "/files/docs/svot/",
    "/html/sites/www.new.nalog.ru/docs/",
    "/html/sites/www.new.nalog.ru/docs/otchet/",
    "/html/sites/www.new.nalog.ru/docs/analit/",
    "/html/sites/www.new.nalog.ru/svod/",
    "/html/sites/www.new.nalog.ru/files/related_activities/statistics_and_analytics/forms/reg/",
    "/html/sites/www.new.nalog.ru/2023/related_activities/statistics_and_analytics/forms/",
)
DATE_RX = re.compile(r"(?<!\d)(0[1-9]|[12]\d|3[01])\.(0[1-9]|1[0-2])\.(20\d{2})(?!\d)")
MAX_SOURCE = 30_000_000


class HistoryError(modern.SourceError):
    pass


def permitted(url, *, page=False):
    p = urlsplit(url)
    if (p.scheme != "https" or p.hostname not in ("www.nalog.gov.ru", "www.nalog.ru")
            or p.port not in (None, 443) or p.username or p.password or p.fragment or p.query):
        raise HistoryError("SOURCE_HOST_OR_URL_UNAPPROVED")
    path = p.path.replace("\\", "/")
    if page:
        if not (path.startswith("/rn77/related_activities/statistics_and_analytics/forms/")
                and path.endswith("/")):
            raise HistoryError("SOURCE_PAGE_PATH_UNAPPROVED")
    elif not (any(path.startswith(prefix) for prefix in PATHS)
              and path.lower().endswith((".xls", ".rar", ".zip"))):
        raise HistoryError("SOURCE_ASSET_PATH_UNAPPROVED")
    return url


class CheckedRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        permitted(newurl, page=not req.full_url.lower().endswith((".rar", ".zip", ".xls")))
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def retrieve(url, *, page=False):
    permitted(url, page=page)
    limit = 4_000_000 if page else MAX_SOURCE
    opener = build_opener(CheckedRedirect())
    request = Request(url, headers={"User-Agent": "Tabularium-FNS-1YUR-2012-History",
                                    "Accept-Encoding": "identity"})
    for attempt in range(3):
        try:
            with opener.open(request, timeout=40) as response:
                permitted(response.geturl(), page=page)
                if response.status != 200:
                    raise HistoryError("SOURCE_HTTP_NOT_200")
                if response.headers.get("Content-Encoding", "identity").lower() != "identity":
                    raise HistoryError("SOURCE_COMPRESSION_UNEXPECTED")
                size = response.headers.get("Content-Length")
                if size and (not size.isdecimal() or int(size) > limit):
                    raise HistoryError("SOURCE_TOO_LARGE")
                raw = response.read(limit + 1)
                if not 0 < len(raw) <= limit:
                    raise HistoryError("SOURCE_EMPTY_OR_TOO_LARGE")
                if size and len(raw) != int(size):
                    raise HistoryError("SOURCE_TRUNCATED")
                if page:
                    if b"<html" not in raw[:3000].lower() and b"<!doctype" not in raw[:3000].lower():
                        raise HistoryError("SOURCE_NOT_HTML")
                else:
                    # Publisher sometimes labels a RAR as ZIP, or an OOXML
                    # workbook as XLS. Validate the *actual* bytes rather
                    # than silently changing the source's URL.
                    if not (raw.startswith(modern.OLE) or raw.startswith(b"Rar!")
                            or raw.startswith(bytes.fromhex("504b0304"))):
                        raise HistoryError("SOURCE_MAGIC_MISMATCH")
                return raw
        except HTTPError as exc:
            if attempt == 2 or exc.code not in (429, 500, 502, 503, 504):
                raise HistoryError("SOURCE_HTTP_" + str(exc.code)) from None
        except (URLError, OSError, TimeoutError):
            if attempt == 2:
                raise HistoryError("SOURCE_NETWORK_FAILED") from None
        time.sleep(attempt + 1)
    raise HistoryError("SOURCE_NETWORK_FAILED")


class ListParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.depth, self.description, self.links = 0, [], []
        self.href = None
        self.items = []

    def handle_starttag(self, tag, attrs):
        if tag == "li":
            if not self.depth:
                self.description, self.links = [], []
            self.depth += 1
        if tag == "a" and self.depth:
            self.href = dict(attrs).get("href", "")
            
    def handle_data(self, data):
        if self.depth:
            self.description.append(data)

    def handle_endtag(self, tag):
        if tag == "a" and self.href is not None:
            self.links.append(self.href.strip())
            self.href = None
        if tag == "li" and self.depth:
            self.depth -= 1
            if not self.depth:
                self.items.append((" ".join(self.description), self.links[:]))


def releases_from_page(raw, page):
    parser = ListParser()
    parser.feed(raw.decode("utf-8-sig"))
    result = {}
    for label, links in parser.items:
        matches = DATE_RX.findall(label)
        if (len(matches) != 1 or
                "регистрации юридических лиц" not in label.lower()):
            continue
        try:
            day = date(*map(int, reversed(matches[0])))
        except ValueError:
            raise HistoryError("SOURCE_DATE_BAD") from None
        if day < MIN_DATE or day.day != 1:
            continue
        candidates = []
        for href in links:
            asset = urljoin(page, href)
            try:
                permitted(asset)
                candidates.append(asset)
            except HistoryError:
                continue
        if not candidates:
            # Some historical month entries have no downloadable official XLS/RAR/ZIP.
            # Record the gap, but keep the independently verified other releases.
            print("::warning::FNS_HISTORY_OFFICIAL_FILE_UNAVAILABLE",
                  day.isoformat(), page, flush=True)
            continue
        if len(set(candidates)) != 1:
            raise HistoryError("SOURCE_ASSET_AMBIGUOUS:" + day.isoformat())
        if day in result and result[day] != candidates[0]:
            raise HistoryError("SOURCE_DATE_DUPLICATE")
        result[day] = candidates[0]
    if not result:
        raise HistoryError("YEAR_RELEASES_NOT_FOUND")
    return result


def discover(start=MIN_DATE, end=date(2026, 11, 1)):
    if not MIN_DATE <= start <= end <= date.today():
        raise HistoryError("HISTORY_RANGE_INVALID")
    gathered, errors = {}, []
    for year in range(start.year, min(end.year, 2026) + 1):
        page = BASE + YEAR_PAGES[year] + "/"
        try:
            releases = releases_from_page(retrieve(page, page=True), page)
            print("FNS_HISTORY_DISCOVERED_YEAR", year, len(releases), flush=True)
        except HistoryError as exc:
            errors.append((year, str(exc)))
            continue
        for day, asset in releases.items():
            if start <= day <= end:
                gathered.setdefault(day, []).append((year, page, asset))
    if errors:
        print("::warning::FNS_HISTORY_YEAR_DISCOVERY_ERRORS", errors, flush=True)
    selected = {}
    for day, variants in gathered.items():
        # The same issue sometimes appears on two yearly publication pages.
        variants.sort(key=lambda x: (x[0] != day.year, x[0] != day.year - 1))
        winner = variants[0]
        if sum(x[0] == winner[0] and x[2] != winner[2] for x in variants):
            raise HistoryError("SAME_YEAR_SOURCE_COLLISION")
        selected[day] = winner[1:]
    if not selected:
        raise HistoryError("HISTORY_RELEASES_ABSENT")
    return dict(sorted(selected.items())), errors


def member_name(names):
    """First part only: (1), _I, or _I_DATE; never auto-select Part II."""
    valid = [name for name in names
             if name.lower().endswith((".xls", ".xlsx"))
             and len(name) < 300
             and not name.startswith(("/", "\\"))
             and ".." not in name.replace("\\", "/").split("/")]
    for pattern in (
        r"\(1\)\.xlsx?\Z",
        r"_I\.xlsx?\Z",
        r"_I_[^/\\]+\.xlsx?\Z",
    ):
        selected = [name for name in valid if re.search(pattern, name, flags=re.I)]
        if selected:
            if len(selected) != 1:
                raise HistoryError("MULTIPLE_PART_I_WORKBOOKS")
            return selected[0]
    if len(valid) == 1:
        if re.search(r"_II(?:_[^/\\]+)?\.xlsx?\Z", valid[0], flags=re.I):
            raise HistoryError("SOURCE_ONLY_PART_II_PRESENT")
        return valid[0]
    raise HistoryError("PART_I_WORKBOOK_UNRESOLVED")

def workbook_from_asset(raw, asset):
    """Interpret actual source container without trusting FNS file extension."""
    declared = urlsplit(asset).path.lower().rsplit(".", 1)[-1]
    if raw.startswith(modern.OLE) or is_spreadsheet_ooxml(raw):
        member = urlsplit(asset).path.rsplit("/", 1)[-1]
        data = raw
        source_container = "standalone_xls" if raw.startswith(modern.OLE) else "standalone_ooxml"
    elif raw.startswith(bytes.fromhex("504b0304")):
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            members = z.infolist()
            if len(members) > 100 or sum(x.file_size for x in members) > 100_000_000:
                raise HistoryError("ZIP_ENTRIES_UNSAFE")
            member = member_name([x.filename for x in members if not x.is_dir()])
            info = z.getinfo(member)
            if info.file_size > modern.MAX_XLS:
                raise HistoryError("ZIP_MEMBER_TOO_LARGE")
            data = z.read(member)
        source_container = "zip"
    elif raw.startswith(b"Rar!"):
        with tempfile.TemporaryDirectory(prefix="fns-1yur-") as tmp:
            path = Path(tmp) / "source.rar"
            path.write_bytes(raw)
            try:
                listing = subprocess.run(["bsdtar", "-tf", str(path)],
                    capture_output=True, text=True, encoding="utf-8",
                    errors="replace", timeout=30)
            except (OSError, subprocess.TimeoutExpired) as exc:
                raise HistoryError("RAR_READER_FAILED") from exc
            if listing.returncode or len(listing.stdout.splitlines()) > 100:
                raise HistoryError("RAR_LIST_FAILED")
            member = member_name(listing.stdout.splitlines())
            extracted = subprocess.run(["bsdtar", "-xOf", str(path), member],
                                       capture_output=True, timeout=45)
            if extracted.returncode:
                raise HistoryError("RAR_EXTRACT_FAILED")
            data = extracted.stdout
        source_container = "rar"
    else:
        raise HistoryError("SOURCE_FORMAT_UNSUPPORTED")
    if not 0 < len(data) <= modern.MAX_XLS:
        raise HistoryError("XLS_MEMBER_SIZE_INVALID")
    if not (data.startswith(modern.OLE) or is_spreadsheet_ooxml(data)):
        raise HistoryError("XLS_MEMBER_INVALID")
    if declared not in ("xls", "xlsx", "zip", "rar"):
        raise HistoryError("UNEXPECTED_SOURCE_FILENAME_EXTENSION")
    if declared in ("zip", "rar") and declared != source_container:
        print("::warning::FNS_SOURCE_CONTAINER_EXTENSION_MISMATCH",
              asset, declared, source_container, flush=True)
    return data, member, source_container

def is_spreadsheet_ooxml(data):
    """Accept mislabeled .xls members only if they are valid OOXML spreadsheets."""
    if not data.startswith(bytes.fromhex("504b0304")):
        return False
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            entries = archive.infolist()
            names = {item.filename for item in entries}
            if not (0 < len(entries) <= 500
                    and sum(item.file_size for item in entries) <= 100_000_000):
                raise HistoryError("XLSX_ZIP_SIZE_LIMIT")
            if "xl/vbaProject.bin" in names:
                raise HistoryError("XLSX_MACROS_NOT_ALLOWED")
            return "[Content_Types].xml" in names and "xl/workbook.xml" in names
    except (zipfile.BadZipFile, EOFError):
        return False


class XlsxSheetAdapter:
    """Cached cell values with xlrd-like read-only access; no formula evaluation."""
    def __init__(self, sheet):
        self.name = sheet.title
        self._rows = [
            tuple("" if value is None else value for value in row)
            for row in sheet.iter_rows(values_only=True)
        ]
        self.nrows = len(self._rows)
        self.ncols = max((len(row) for row in self._rows), default=0)

    def cell_value(self, row, col):
        if row < 0 or col < 0 or row >= self.nrows or col >= self.ncols:
            return ""
        return self._rows[row][col]


class XlsxBookAdapter:
    def __init__(self, file_bytes):
        try:
            import openpyxl
        except ImportError as exc:
            raise HistoryError("OPENPYXL_REQUIRED_FOR_OOXML_HISTORY") from exc
        try:
            self._book = openpyxl.load_workbook(
                io.BytesIO(file_bytes), read_only=True, data_only=True,
                keep_links=False
            )
        except Exception as exc:
            raise HistoryError("OOXML_WORKBOOK_UNREADABLE") from exc
        self._sheets = {}

    def sheet_names(self):
        return self._book.sheetnames

    def sheet_by_name(self, name):
        if name not in self._sheets:
            if name not in self._book.sheetnames:
                raise HistoryError("OOXML_SHEET_NOT_FOUND:" + name)
            self._sheets[name] = XlsxSheetAdapter(self._book[name])
        return self._sheets[name]

    def release_resources(self):
        self._book.close()


def open_source_workbook(file_bytes):
    if file_bytes.startswith(modern.OLE):
        try:
            import xlrd
        except ImportError as exc:
            raise HistoryError("XLRD_REQUIRED") from exc
        try:
            return xlrd.open_workbook(file_contents=file_bytes, on_demand=True)
        except Exception as exc:
            raise HistoryError("XLS_UNREADABLE") from exc
    if is_spreadsheet_ooxml(file_bytes):
        return XlsxBookAdapter(file_bytes)
    raise HistoryError("SOURCE_WORKBOOK_TYPE_UNSUPPORTED")


def _header_row(sheet):
    """Require both printed alphabetic column labels and source indicator 1."""
    matches = [
        row for row in range(min(22, sheet.nrows))
        if str(sheet.cell_value(row, 0)).strip().upper() in ("А", "A")
        and str(sheet.cell_value(row, 1)).strip().upper() in ("Б", "B")
        and modern.code(sheet.cell_value(row, 2), 2) == "01"
    ]
    if len(matches) != 1:
        raise HistoryError("INDICATOR_NUMBER_ROW_UNRESOLVED")
    return matches[0]


def indicator_plan(sheet):
    """Select constructs from the publisher's column captions and numbers.

    Older editions move or omit bankruptcy states. The raw source indicator
    number, not the present-day equivalent, becomes the CSV prefix.
    """
    header_row = _header_row(sheet)
    captions = {}
    for col in range(2, sheet.ncols):
        text = " ".join(str(sheet.cell_value(row, col)).replace("\n", " ").lower()
                        for row in range(4, header_row))
        captions[col] = re.sub(r"\s+", " ", text).strip()
    proceedings = [col for col, text in captions.items()
                   if re.search(r"процедур\w*.*банкротств", text)]
    ceased = [col for col, text in captions.items()
              if "в порядке банкротства" in text]
    if len(ceased) != 1 or len(proceedings) > 1:
        raise HistoryError("BANKRUPTCY_CAPTION_AMBIGUOUS")
    loc = {"total": 2, "ceased_bankruptcy": ceased[0]}
    if proceedings:
        loc["in_bankruptcy_procedure"] = proceedings[0]
    result = {}
    for meaning, col in loc.items():
        number = modern.code(sheet.cell_value(header_row, col), 2)
        if number is None:
            raise HistoryError("SOURCE_INDICATOR_CODE_MISSING")
        result[meaning] = (col, "c" + number, str(int(number)))
    if len({value[0] for value in result.values()}) != len(result):
        raise HistoryError("SOURCE_SELECTED_COLUMNS_OVERLAP")
    return header_row, result


def _geography(sheet, row):
    """Return the original geographic key without guessing a district code."""
    name = sheet.cell_value(row, 1)
    if not isinstance(name, str) or not name.strip():
        return None
    name_lower = name.strip().casefold()
    number = modern.code(sheet.cell_value(row, 0), 2)
    if name_lower == "российская федерация" or "федеральный округ" in name_lower:
        if number is not None:
            raise HistoryError("AGGREGATE_HAS_UNEXPECTED_NUMERIC_CODE")
        return ("", name)
    if number is not None and modern.REGION_RE.fullmatch(number):
        return (number, name)
    return None


def _kind_control(book, geography, kinds, mappings_by_kind, expected):
    """Cross-check each *reported* observation against its transposed sheet."""
    code, name = geography
    candidates = [code] if code else [name, name.strip()]
    sheet_name = next((n for n in candidates if n in book.sheet_names()), None)
    if sheet_name is None and not code:
        return 0, []
    if sheet_name is None:
        raise HistoryError("REGION_CONTROL_SHEET_MISSING:" + code)
    sheet = book.sheet_by_name(sheet_name)
    found = {}
    for row in range(sheet.nrows):
        if sheet.ncols < 3:
            continue
        kind = modern.code(sheet.cell_value(row, 1), 4)
        if kind not in kinds:
            continue
        if kind in found:
            raise HistoryError("DUPLICATE_CONTROL_KIND:" + str(geography))
        found[kind] = {}
        for meaning, (col, _, _) in mappings_by_kind[kind].items():
            if col >= sheet.ncols:
                raise HistoryError("CONTROL_MEASURE_COLUMN_MISSING")
            found[kind][meaning] = modern.integer(
                sheet.cell_value(row, col), "CONTROL_VALUE_NOT_INTEGER")
    # The transposed region view can itself omit publisher categories.
    # Such omissions are recorded as source inconsistencies. They do not
    # erase values present on the selected legal-kind worksheets.
    disagreements = []
    for missing_kind in sorted(set(kinds) - set(found)):
        disagreements.append({
            "territory_code": code,
            "territory_name": name,
            "kind": missing_kind,
            "issue": "REGION_CONTROL_KIND_NOT_PUBLISHED",
            "kind_sheet_values": expected[missing_kind],
        })
    checked = 0
    for kind in sorted(set(kinds) & set(found)):
        for meaning in mappings_by_kind[kind]:
            checked += 1
            if found[kind][meaning] != expected[kind][meaning]:
                disagreements.append({
                    "territory_code": code,
                    "territory_name": name,
                    "kind": kind,
                    "meaning": meaning,
                    "issue": "REGION_CONTROL_VALUE_DIFFERS",
                    "kind_sheet_value": expected[kind][meaning],
                    "region_sheet_value": found[kind][meaning],
                })
    return checked, disagreements


def is_registration_record_label(label):
    """Exclude a count of registration *records*, not a legal-entity kind.

    This is based exclusively on the current release's national-summary label.
    It does not exclude legal entities merely described as specially registered.
    """
    if not isinstance(label, str):
        return False
    words = " ".join(label.casefold().split())
    return bool(re.search(r"запис\w*\s+(?:о\s+)?(?:государственн\w*\s+)?регистрац\w*", words)
                or re.search(r"регистрационн\w*\s+запис\w*", words))


def extract_observations(xls, reference_date):
    """Preserve the complete printed geographic order and source metric coverage."""
    book = open_source_workbook(xls)
    try:
        sheet_names = set(book.sheet_names())
        candidate_codes = sorted(name for name in sheet_names
                                if re.fullmatch(r"1[0-2][0-9]{2}", name)
                                and name != "1300")
        if not candidate_codes and "Российская Федерация" in sheet_names:
            national_title = str(
                book.sheet_by_name("Российская Федерация").cell_value(0, 0)
            ).casefold()
            if "раздел 2" in national_title:
                raise HistoryError("SOURCE_SECTION_ONE_NOT_PUBLISHED")
        if not (12 <= len(candidate_codes) <= 90
                and "Российская Федерация" in sheet_names):
            raise HistoryError("LEGAL_KIND_SHEETS_UNEXPECTED")
        nation = book.sheet_by_name("Российская Федерация")
        kind_labels_all = {}
        for row in range(nation.nrows):
            number = modern.code(nation.cell_value(row, 1), 4) if nation.ncols >= 2 else None
            if number in candidate_codes:
                label = nation.cell_value(row, 0)
                if not isinstance(label, str) or not label.strip():
                    raise HistoryError("SOURCE_KIND_DESCRIPTION_MISSING:" + number)
                if number in kind_labels_all and kind_labels_all[number] != label:
                    raise HistoryError("SOURCE_KIND_DESCRIPTION_CONFLICT:" + number)
                kind_labels_all[number] = label
        if set(kind_labels_all) != set(candidate_codes):
            raise HistoryError("SOURCE_NATIONAL_KIND_SUMMARY_INCOMPLETE")
        excluded_non_entity_sheets = {
            code: label for code, label in kind_labels_all.items()
            if is_registration_record_label(label)
        }
        kinds = [code for code in candidate_codes
                 if code not in excluded_non_entity_sheets]
        if not 12 <= len(kinds) <= 90:
            raise HistoryError("LEGAL_ENTITY_KIND_COUNT_UNEXPECTED")
        if excluded_non_entity_sheets:
            print("FNS_SOURCE_NON_ENTITY_SHEETS_EXCLUDED",
                  reference_date, sorted(excluded_non_entity_sheets), flush=True)
        kind_labels = {code: kind_labels_all[code] for code in kinds}
        master_order = None
        order_disagreements = []
        excluded_incomplete_kind_sheets = {}
        records = {}
        common_mapping = None
        mappings_by_kind = {}
        for kind in kinds:
            sheet = book.sheet_by_name(kind)
            header_row = _header_row(sheet)
            if sheet.ncols == 3:
                # Publisher prints only indicator 1 for this legal-kind sheet.
                if modern.code(sheet.cell_value(header_row, 2), 2) != "01":
                    raise HistoryError("TOTAL_ONLY_SHEET_NUMBER_UNEXPECTED:" + kind)
                mapping = {"total": (2, "c01", "1")}
            else:
                if common_mapping is None:
                    header_row, mapping = indicator_plan(sheet)
                    common_mapping = dict(mapping)
                else:
                    mapping = common_mapping
                    for meaning, (col, _, number) in mapping.items():
                        if (sheet.ncols <= col or
                                modern.code(sheet.cell_value(header_row, col), 2)
                                != str(number).zfill(2)):
                            raise HistoryError(
                                "INDICATOR_CODE_DIFFERS_BETWEEN_KINDS:" +
                                kind + ":" + meaning)
            mappings_by_kind[kind] = mapping
            order = []
            for row in range(header_row + 1, sheet.nrows):
                geo = _geography(sheet, row)
                if geo is None:
                    continue
                counts = {
                    meaning: modern.integer(sheet.cell_value(row, col),
                                            "SOURCE_COUNT_NOT_INTEGER")
                    for meaning, (col, _, _) in mapping.items()
                }
                if geo in order:
                    raise HistoryError("DUPLICATE_GEOGRAPHY_ROW")
                order.append(geo)
                records.setdefault(geo, {})[kind] = counts
            if master_order is None:
                master_order = order
            elif order != master_order:
                if set(order) != set(master_order):
                    excluded_incomplete_kind_sheets[kind] = {
                        "reason": "SOURCE_KIND_WORKSHEET_GEOGRAPHIC_COVERAGE_DIFFERS",
                        "missing_geographies": [
                            list(geo) for geo in master_order if geo not in order],
                        "extra_geographies": [
                            list(geo) for geo in order if geo not in master_order],
                    }
                else:
                    first = next((i for i, (left, right) in
                                  enumerate(zip(master_order, order))
                                  if left != right), None)
                    order_disagreements.append({
                        "kind_code": kind,
                        "first_different_source_row_index": first,
                        "canonical_source_kind_code": kinds[0],
                        "issue": "SAME_PUBLISHED_TERRITORIES_DIFFERENT_ORDER",
                    })
        if excluded_incomplete_kind_sheets:
            retained = [k for k in kinds if k not in excluded_incomplete_kind_sheets]
            reviewed_2019_sparse_release = (
                reference_date == date(2019, 6, 1)
                and retained == ["1000"]
                and len(excluded_incomplete_kind_sheets) == 32
                and all(
                    [list(geo) for geo in master_order if geo == ("53", "Новгородская область")]
                    == detail["missing_geographies"]
                    and not detail["extra_geographies"]
                    for detail in excluded_incomplete_kind_sheets.values()
                )
            )
            if (len(excluded_incomplete_kind_sheets) > 8
                    and not reviewed_2019_sparse_release):
                raise HistoryError("TOO_MANY_INCOMPLETE_SOURCE_KIND_SHEETS:" +
                                   str(len(excluded_incomplete_kind_sheets)))
            kinds = retained
            kind_labels = {k: kind_labels[k] for k in kinds}
            for geo in list(records):
                if geo not in master_order:
                    del records[geo]
                    continue
                for ignored in excluded_incomplete_kind_sheets:
                    records[geo].pop(ignored, None)
            print("::warning::FNS_SOURCE_INCOMPLETE_KIND_SHEETS_EXCLUDED",
                  reference_date, len(excluded_incomplete_kind_sheets),
                  excluded_incomplete_kind_sheets, flush=True)
        if not (12 <= len(kinds) <= 90 or
                (reference_date == date(2019, 6, 1) and kinds == ["1000"])):
            raise HistoryError("TOO_FEW_GEOGRAPHICALLY_COMPLETE_KINDS")
        if common_mapping is None:
            raise HistoryError("SOURCE_BANKRUPTCY_COLUMNS_NOT_PUBLISHED")
        if (not master_order or master_order[0][0] != "" or
                master_order[0][1].strip().casefold() != "российская федерация"):
            raise HistoryError("SOURCE_RUSSIA_ROW_NOT_FIRST")
        districts = [x for x in master_order if not x[0] and
                     "федеральный округ" in x[1].casefold()]
        subjects = [x for x in master_order if x[0]]
        if (not 6 <= len(districts) <= 9 or
                not 60 <= len(subjects) <= 110 or
                len(master_order) != 1 + len(districts) + len(subjects)):
            raise HistoryError("SOURCE_GEOGRAPHY_PERIMETER_UNEXPECTED")
        repeated = {
            code: [name for k, name in subjects if k == code]
            for code, _ in subjects
            if sum(1 for k, _ in subjects if k == code) > 1
        }
        if repeated:
            print("::warning::FNS_SOURCE_OVERLAPPING_TERRITORY_PERIMETERS",
                  reference_date, repeated, flush=True)
        if any(set(records[geo]) != set(kinds) for geo in master_order):
            raise HistoryError("KIND_COVERAGE_INCOMPLETE")
        source_differences = []
        for kind in kinds:
            for meaning in mappings_by_kind[kind]:
                total = int(records[master_order[0]][kind][meaning])
                territorial = sum(int(records[geo][kind][meaning]) for geo in subjects)
                if total != territorial:
                    source_differences.append({
                        "kind_code": kind, "meaning": meaning,
                        "reported_russia": total, "sum_territorial_rows": territorial,
                        "difference": total - territorial,
                    })
        if source_differences:
            print("::warning::FNS_SOURCE_NATIONAL_TERRITORIAL_DIFFERENCES",
                  reference_date, len(source_differences),
                  source_differences[:5], flush=True)
        crosschecked = 0
        orientation_differences = []
        for geo in master_order:
            if geo[0] in repeated:
                # A single code does not identify which of the source's
                # overlapping territories a transposed sheet represents.
                # Both rows remain in the evidence; do not double-match them.
                continue
            cells, disagreements = _kind_control(
                book, geo, kinds, mappings_by_kind, records[geo])
            crosschecked += cells
            orientation_differences.extend(disagreements)
            if len(orientation_differences) > 5000:
                raise HistoryError("SOURCE_ORIENTATION_CONFLICT_TOO_BROAD")
        if orientation_differences:
            print("::warning::FNS_SOURCE_REPRESENTATION_DISAGREEMENTS",
                  reference_date, len(orientation_differences),
                  orientation_differences[:5], flush=True)
        result_columns = ["region_code", "region_name"]
        coverage = {}
        metric_order = ("total", "in_bankruptcy_procedure", "ceased_bankruptcy")
        for meaning in metric_order:
            matching = [kind for kind in kinds if meaning in mappings_by_kind[kind]]
            if not matching:
                continue
            prefixes = {mappings_by_kind[kind][meaning][1] for kind in matching}
            if len(prefixes) != 1:
                raise HistoryError("SOURCE_METRIC_CODE_INCONSISTENT")
            prefix = next(iter(prefixes))
            result_columns.extend(prefix + "_" + kind for kind in matching)
            coverage[meaning] = matching
        output = io.StringIO(newline="")
        writer = csv.writer(output, lineterminator="\n")
        writer.writerow(result_columns)
        for geo in master_order:
            line = [geo[0], geo[1]]
            for meaning in metric_order:
                for kind in coverage.get(meaning, []):
                    line.append(records[geo][kind][meaning])
            writer.writerow(line)
        source_map = {
            meaning: {"source_column_index_0based": column,
                      "source_indicator": number, "csv_prefix": prefix}
            for meaning, (column, prefix, number) in common_mapping.items()
        }
        return output.getvalue().encode("utf-8"), {
            "rows": len(master_order),
            "regions": len(subjects),
            "federal_districts": len(districts),
            "legal_kinds": len(kinds),
            "source_indicator_map": source_map,
            "source_kind_metric_coverage": coverage,
            "crosschecked_values": crosschecked,
            "kind_codes": kinds,
            "national_territorial_differences": source_differences,
            "overlapping_territory_codes": repeated,
            "geographic_order": "canonical_first_legal_kind_sheet",
            "source_sheet_order_disagreements": order_disagreements,
            "orientation_disagreements_count": len(orientation_differences),
            "orientation_disagreements_sha256": (
                hashlib.sha256(json.dumps(orientation_differences,
                   ensure_ascii=False, sort_keys=True,
                   separators=(",", ":")).encode("utf-8")).hexdigest()
                if orientation_differences else None),
            "orientation_disagreements": orientation_differences[:50],
            "kind_labels": kind_labels,
            "excluded_source_non_entity_sheets": excluded_non_entity_sheets,
            "excluded_incomplete_kind_sheets": excluded_incomplete_kind_sheets,
        }
    finally:
        book.release_resources()


def capture(reference_date, page, source_url):
    raw = retrieve(source_url)
    xls, member, format_name = workbook_from_asset(raw, source_url)
    data, shape = extract_observations(xls, reference_date)
    shape.update({"source_page": page, "archive_url": source_url,
                  "archive_sha256": hashlib.sha256(raw).hexdigest(),
                  "member_name": member, "member_sha256": hashlib.sha256(xls).hexdigest(),
                  "container_format": format_name})
    return data, shape
