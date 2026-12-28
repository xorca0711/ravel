"""Run the frozen A23 verifier in its recorded layout, outside the working tree."""
import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "analysis"))
from lib.path_migrations import entries, resolve_entry, safe_path

QUESTION = "RQ_Specified/A23_slc34a2_transition_homeostasis/"
VERIFIER = QUESTION + "scripts/08_verify_external_current.py"


def verify(with_raw=False):
    # The original verifier resolves historical receipts relative to its own
    # filename. Rebuild only the files witnessed by the migration manifest.
    with tempfile.TemporaryDirectory(prefix="a23-") as folder:
        scratch = Path(folder).resolve()
        for item in entries(ROOT):
            if item["from"].startswith(QUESTION):
                source = resolve_entry(ROOT, item)
                target = safe_path(scratch, item["from"])
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source, target)

        command = [sys.executable, "-B", str(scratch / VERIFIER)]
        if with_raw:
            # Raw inputs are local and may reside on a separate volume.
            for run in ("external_pilot_v2", "published_cell_audit_v1"):
                record = scratch / QUESTION / "metadata" / run / "run_record.json"
                for entry in json.loads(record.read_bytes())["inputs"]:
                    name = entry["path"]
                    if name.startswith("raw_data/"):
                        target = safe_path(scratch, name)
                        if not target.exists():
                            target.parent.mkdir(parents=True, exist_ok=True)
                            shutil.copyfile(safe_path(ROOT, name), target)
            command.append("--with-raw")
        subprocess.run(command, cwd=scratch, check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--with-raw", action="store_true")
    verify(parser.parse_args().with_raw)
