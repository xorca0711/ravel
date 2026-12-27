"""Display-only editions of the three neighbouring galleries. Run via the research gate."""
import json
from pathlib import Path
import sys

import matplotlib as mpl
mpl.use("Agg")
import pymupdf

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
from figure_style_v1 import use_style


def vector_pages(sources, folder):
    from figure_layers_v1 import recolour_pdf, recolour_svg
    pages = []
    for svg in sources:
        if svg.suffix != ".svg":
            continue
        pdf, index = svg.with_suffix(".pdf"), 0
        if svg.stem in ("Di26_F20", "Di26_F21", "Di26_F22", "Di26_F23"):
            number = int(svg.stem[-2:])
            pdf = svg.with_name("Di26_recall.pdf" if number < 22 else "Di26_phase10.pdf")
            index = number % 2
        if pdf not in sources:
            raise ValueError(f"Unbound plate {pdf}")
        recolour_svg(svg, folder / svg.name)
        recolour_pdf(pdf, index, folder / (svg.stem+".pdf"))
        pages.append(svg.stem)
    return pages


def main(contract, folder):
    use_style()
    spec = json.loads(contract.read_bytes())
    inputs = [Path(i["path"]) for i in spec["inputs"]]
    article = spec["owner"].split("-")[0]
    pages = vector_pages(inputs, folder) if article != "Pe25" else []
    if article == "Pe25":
        from figure_tables_v1 import pestal
        pages.extend(pestal(folder))
    if article == "Di26":
        from figure_tables_v1 import divekar
        pages.extend(divekar(folder))
    if pages != [Path(f).stem for f in spec["expected_outputs"] if f.endswith(".svg")]:
        raise ValueError("Check panel count and order against the contract")
    with pymupdf.open() as gallery:
        for stem in pages:
            with pymupdf.open(folder/(stem+".pdf")) as page:
                if len(page) != 1 or not page[0].get_text().strip():
                    raise ValueError(f"Missing page text in {stem}")
                gallery.insert_pdf(page)
        gallery.set_toc([[1, stem.replace("_", " "), i] for i,stem in enumerate(pages,1)])
        gallery.set_metadata({"title": spec["expected_outputs"][0].split("_")[0]+" | Ravel figures"})
        gallery.save(folder/spec["expected_outputs"][0], garbage=4, deflate=True)


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
