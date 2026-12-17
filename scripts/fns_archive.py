"""Validate the current FNS records against the append-only publication journal."""
from datetime import date
from hashlib import sha256
from pathlib import Path

if __package__:
    from .corpus_paths import require_layout
    from .migrated_flake_paths import current_csv_path
else:
    from corpus_paths import require_layout
    from migrated_flake_paths import current_csv_path


def checked_target(repo: Path, source, day: date) -> Path:
    """Only direct files in the declared collection and year are eligible."""
    relative = source.file_for(day)
    path = repo / relative
    if (path.parent != repo / source.CORPUS / str(day.year)
            or current_csv_path(relative) != relative.as_posix()
            or path.resolve() != path):
        raise ValueError(f"INVALID_FNS_RECORD_PATH:{path}")
    return path


def verify_archive(repo: Path, source, events) -> int:
    """Each date has one current CSV. Earlier event hashes belong to Git history."""
    require_layout(repo)
    root = repo / source.CORPUS
    if root.resolve() != root or not root.is_dir():
        raise ValueError(f"INVALID_FNS_COLLECTION:{root}")

    latest = {}
    manifest_hash = None
    for item in events:
        if item["type"] == "NOTIFIED":
            continue
        if not isinstance(item.get("reference_date"), str) or not isinstance(item.get("csv_path"), str):
            raise ValueError("INVALID_FNS_EVENT")
        day = date.fromisoformat(item["reference_date"])
        path = checked_target(repo, source, day)
        if current_csv_path(item["csv_path"]) != path.relative_to(repo).as_posix():
            raise ValueError(f"FNS_EVENT_PATH_MISMATCH:{day}")
        latest[path] = item.get("csv_sha256")
        if item["type"] == "SCHEMA_MIGRATED":
            if manifest_hash is None:
                manifest = root / "field-provenance.json"
                if not manifest.is_file() or manifest.is_symlink():
                    raise ValueError("INVALID_FNS_MANIFEST")
                manifest_hash = sha256(manifest.read_bytes()).hexdigest()
            if manifest_hash != item.get("manifest_sha256"):
                raise ValueError("FNS_MANIFEST_HASH_MISMATCH")

    files = set(root.rglob("*.csv"))
    if not files:
        raise ValueError(f"EMPTY_FNS_COLLECTION:{root}")
    if files != latest.keys():
        raise ValueError(f"FNS_MEMBERSHIP_MISMATCH:{min(files ^ latest.keys())}")

    for path in sorted(files):
        content = path.read_bytes()
        if sha256(content).hexdigest() != latest[path]:
            raise ValueError(f"FNS_EVENT_HASH_MISMATCH:{path}")
        source.read_csv(content)
    return len(files)


def publication_paths_valid(paths, source, journal: str) -> bool:
    """A publication commit may only include the journal and its own dated records."""
    if journal not in paths:
        return False
    for path in paths:
        if path == journal:
            continue
        try:
            day = date.fromisoformat(Path(path).name[:10])
            if path != source.file_for(day).as_posix() or current_csv_path(path) != path:
                return False
        except ValueError:
            return False
    return True
