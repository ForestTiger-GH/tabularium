"""Public repository paths, independent of any local data-processing profile."""
from pathlib import Path

DATA = "data"
ORIGINALS = f"{DATA}/originals"
READABLES = f"{DATA}/readables"
RECORDS = f"{DATA}/records"
REGISTRY = f"{DATA}/_registry"
WIKI = f"{DATA}/wiki"

_AUTHORITIES = f"{RECORDS}/russia/authorities"
FNS_LEGAL = f"{_AUTHORITIES}/fns/1yur"
FNS_SME = f"{_AUTHORITIES}/fns/sme"
CBR_NETWORK = f"{_AUTHORITIES}/cbr/service-network"
IFRS_FAMILY = "russia/corporate-disclosures/financial-reporting/ifrs"


def require_layout(root: Path) -> None:
    """Refuse an incomplete, mixed or redirected checkout before publication."""
    root = Path(root).resolve(strict=True)
    for name in ("scrolls", "flakes", "originals", "registry"):
        path = root / name
        if path.exists() or path.is_symlink():
            raise ValueError(f"Unexpected legacy corpus root: {name}")
    for name in (DATA, ORIGINALS, READABLES, RECORDS, REGISTRY, WIKI):
        path = root / name
        if not path.is_dir() or path.is_symlink() or path.resolve() != path:
            raise ValueError(f"Invalid corpus directory: {name}")
    marker = root / DATA / "README.md"
    if not marker.is_file() or marker.is_symlink():
        raise ValueError("Missing or redirected data/README.md")
