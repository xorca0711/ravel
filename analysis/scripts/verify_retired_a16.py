"""Check the original A16 Stage 1 evidence in its recorded directory layout."""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "analysis"))
from lib.path_migrations import entries, resolve_entry, safe_path

QUESTION = "RQ_Specified/A16_cd177_state_attribution/"
VERIFIER = QUESTION + "scripts/verify_stage1_evidence.py"
CONTRACT = "Research Article/gate2_C2_england_2025/config/continuation_contract.json"


def verify():
    # The archived verifier locates the England contract two levels above A16.
    # Restore that relative path in isolation, leaving the frozen script intact.
    with tempfile.TemporaryDirectory(prefix="a16-") as folder:
        scratch = Path(folder).resolve()
        for item in entries(ROOT):
            if item["from"].startswith(QUESTION):
                target = safe_path(scratch, item["from"])
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(resolve_entry(ROOT, item), target)
        contract = safe_path(scratch, CONTRACT)
        contract.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(safe_path(ROOT, CONTRACT), contract)
        subprocess.run([sys.executable, "-B", str(scratch / VERIFIER)],
                       cwd=scratch, check=True)


if __name__ == "__main__":
    verify()
