"""Validate the source inventory, stage ledger and run outputs for delivery."""
import csv
import hashlib
import subprocess
import sys
from pathlib import Path
from shutil import copyfile

root = Path("raw_data/NU21")
here = Path(__file__).parent
out = Path(sys.argv[1])
with (root/"sources.tsv").open() as f:
    sources = list(csv.DictReader(f, delimiter="\t"))
assert len({r["file"] for r in sources}) == len(sources)
assert len([r for r in sources if r["file"].startswith("NIHMS1685643-supplement-")]) == 14
for r in sources:
    if r["contract_location"] == "-":
        continue
    file = Path(r["contract_location"])
    assert file.stat().st_size == int(r["bytes"]), file
    with file.open("rb") as stream:
        assert hashlib.file_digest(stream,"sha256").hexdigest() == r["sha256"], file
with (root/"STAGE_STATUS.tsv").open() as f:
    status = list(csv.DictReader(f,delimiter="\t"))
assert {r["stage"] for r in status} == {f"S{i}" for i in range(5)}
assert all(all(r.values()) for r in status)
for name in ("sources.tsv","STAGE_STATUS.tsv"):
    copyfile(root/name,out/name)
with (out/"arithmetic.txt").open("wb") as report:
    subprocess.run([sys.executable,str(here/"verify_nu21.py")],stdout=report,check=True)
