"""Reproduce D's synthetic display checks and match each PDF bookmark to its page."""
import json
from pathlib import Path
import sys
import unittest

import pymupdf


def main(contract, out):
    root = Path(__file__).resolve().parents[2]
    sys.path.insert(0, str(root))
    suite = unittest.defaultTestLoader.discover(str(root/"analysis/tests"), "test_figure_style_v1.py")
    checks = unittest.TextTestRunner().run(suite)
    if not checks.wasSuccessful() or checks.skipped or checks.testsRun != 4:
        raise RuntimeError("All four style fixtures must pass in the renderer environment")
    spec = json.loads(contract.read_bytes())
    files = {Path(row["path"]) for row in spec["inputs"]}
    matched = set()
    rows = ["gallery\tpage\tfigure\ttext_match"]
    for book in sorted(f for f in files if f.stem.endswith("_gallery")):
        with pymupdf.open(book) as doc:
            toc = doc.get_toc()
            if [row[2] for row in toc] != list(range(1, len(doc)+1)):
                raise ValueError(f"Bookmark mismatch in {book}")
            for _, _, number in toc:
                single = next(source for source in spec["inputs"] if source["study_id"] ==
                              book.parent.name and source["unit_ids"] == [f"page-{number}"])
                source = Path(single["path"])
                with pymupdf.open(source) as page:
                    labels = page[0].get_text().strip()
                    if len(page) != 1 or not labels or doc[number-1].get_text().strip() != labels:
                        raise ValueError(f"Page text differs from {source}")
                matched.add(source)
                rows.append(f"{book.name}\t{number}\t{source.name}\ttrue")
        matched.add(book)
    if len(rows) != 79 or len(files) != 82 or files != matched:
        raise ValueError("Each of the 78 single pages must appear in one of the four PDF books")
    (out/"page_index.tsv").write_bytes(("\n".join(rows)+"\n").encode())


if __name__ == "__main__":
    main(Path(sys.argv[1]),Path(sys.argv[2]))
