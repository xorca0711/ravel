"""Restore the exact public inputs declared by the numerical contracts."""
import csv
import hashlib
import urllib.request
from pathlib import Path
from shutil import copyfileobj

manifest = Path("analysis/research/runs/nu21_validation_v1/sources.tsv")
with manifest.open(newline="") as f:
    for row in csv.DictReader(f, delimiter="\t"):
        if row["contract_location"] == "-":
            continue
        path = Path(row["contract_location"])
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists():
            with path.open("rb") as contents:
                if hashlib.file_digest(contents, "sha256").hexdigest() != row["sha256"]:
                    raise ValueError(f"Existing file differs from contract: {path}")
            continue
        staging = path.with_suffix(path.suffix+".partial")
        with urllib.request.urlopen(row["url"], timeout=90) as response, staging.open("xb") as stream:
            copyfileobj(response, stream)
        with staging.open("rb") as contents:
            if hashlib.file_digest(contents, "sha256").hexdigest() != row["sha256"]:
                raise ValueError(f"Downloaded file differs from contract: {staging}")
        staging.rename(path)
