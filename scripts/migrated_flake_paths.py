"""Resolve recorded addresses on reads. Never change historical evidence.

For an exact historical edition, verify the recorded hash or open the pinned
Git revision. Resolving a current address alone cannot establish that edition.
"""
from datetime import date
from pathlib import Path, PureWindowsPath
import re

if __package__:
    from .corpus_paths import CBR_NETWORK, FNS_LEGAL, FNS_SME, IFRS_FAMILY, READABLES, RECORDS
else:
    from corpus_paths import CBR_NETWORK, FNS_LEGAL, FNS_SME, IFRS_FAMILY, READABLES, RECORDS

_OLD_CBR = "scrolls/russia/authorities/bank-of-russia/credit-institution-structural-units"
_OLD_FNS = "scrolls/russia/authorities/federal-tax-service"
_NETWORK = "flakes/banking/service-network"
_ROUTES = {
    "OFFICES": (CBR_NETWORK, _OLD_CBR, f"{_NETWORK}/bank-regional-offices"),
    "OFFICES-REG": (CBR_NETWORK, _OLD_CBR, f"{_NETWORK}/territorial-offices"),
    "1-YUR": (FNS_LEGAL, f"{_OLD_FNS}/legal-entity-registration",
              "flakes/organizations/legal-entity-population"),
    "SME-REG": (FNS_SME, f"{_OLD_FNS}/sme-registry-statistics",
                "flakes/organizations/sme-register-population"),
}
_DATED = re.compile(r"([0-9]{4}-[0-9]{2}-[0-9]{2})_([A-Z0-9-]+)\.csv")
_PERIOD = re.compile(r"([0-9]{4})М(03|06|09|12)")


def _relative(path: str | Path) -> str:
    value = path.as_posix() if isinstance(path, Path) else path
    if (PureWindowsPath(value).anchor or "\\" in value or "\0" in value or
            any(part in {"", ".", ".."} for part in value.split("/"))):
        raise ValueError("Expected a repository-relative path")
    return value


def current_csv_path(path: str | Path) -> str:
    """Map only registered regional CSV routes. Leave other relative paths alone."""
    value = _relative(path)
    parts = value.rsplit("/", 2)
    if len(parts) != 3:
        return value
    folder, year, name = parts
    if folder not in {route for group in _ROUTES.values() for route in group}:
        return value
    match = _DATED.fullmatch(name)
    if not match:
        if name.endswith(".csv"):
            raise ValueError(f"Unknown regional archive filename: {name}")
        return value
    day, tag = match.groups()
    routes = _ROUTES.get(tag, ())
    if folder not in routes or year != day[:4]:
        raise ValueError(f"Regional archive path does not match the series or year: {value}")
    stamp = date.fromisoformat(day)
    if tag in {"OFFICES-REG", "1-YUR"} and stamp.day != 1:
        raise ValueError(f"Expected a first-of-month observation: {day}")
    if tag == "SME-REG" and stamp.day != 10 and day != "2016-08-01":
        raise ValueError(f"Invalid SME reference date: {day}")
    return f"{routes[0]}/{year}/{name}"


def current_ifrs_path(path: str | Path) -> str:
    """Locate a stored IFRS report or paired extract from its original address."""
    value = _relative(path)
    old = f"scrolls/{IFRS_FAMILY}/"
    if value.startswith(old):
        return f"{READABLES}/{IFRS_FAMILY}/" + value[len(old):]
    if value.startswith("flakes/ifrs/"):
        tail = value.removeprefix("flakes/ifrs/")
        if tail in {"template.csv", "extra_template.csv"}:
            return f"{RECORDS}/{IFRS_FAMILY}/{tail}"
        period, _, name = tail.partition("/")
        match = _PERIOD.fullmatch(period)
        if (not match or "/" in name or not name.startswith(period + "_")
                or not name.endswith(".csv")):
            raise ValueError(f"Invalid historical IFRS extract: {value}")
        return f"{RECORDS}/{IFRS_FAMILY}/{match[1]}/{period}/{name}"
    return value
