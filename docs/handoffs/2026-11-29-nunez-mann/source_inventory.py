"""Capture public accession metadata or replay a frozen paper-specific source inventory."""
import argparse
import csv
import hashlib
import io
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen


# The final two columns distinguish the retrieved assay from the comparison it could support.
SOURCES = {
    "N1": [
        ("geo", "GSE168012", "RNA, ChIP and WGBS", "Library expression and chromatin; longitudinal flow and clone histories require separate sources."),
    ],
    "N2": [
        ("biorxiv", "10.64898/2026.10.21.760774", "Preprint version", "Locate Fig. 2 establishment and maintenance assays and reported Tables S1–S5."),
        ("ena", "PRJNA1477060", "EM-seq run catalogue", "Public run links, if present, still require a culture, treatment and repeat-annotation crosswalk."),
    ],
    "M1": [
        ("biorxiv", "10.1101/2024.09.26.615103", "Preprint version", "Locate primary-cell blots, source lanes, functional assays and proteomics supplements separately."),
        *[("geo", acc, "Published human tumor RNA context", "Shared reference used in Fig. 6; cannot measure selective kinase protein loss.") for acc in ("GSE146771", "GSE99254", "GSE98638")],
    ],
    "M2": [
        ("geo", "GSE235007", "Parent series", "Inventory children; parent and children overlap."),
        ("geo", "GSE235005", "Chromatin", "Resolve assay, mark, condition, reference build and independent pools before comparing signal."),
        ("geo", "GSE235006", "Bulk RNA", "Deposited FPKM supports expression in sampled TIL pools."),
        ("geo", "GSE235195", "MC38 single-cell RNA", "Reference context; verify sample and donor identities before within-state comparisons."),
    ],
}

def address(kind, accession):
    if kind == "geo":
        return "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?" + urlencode(
            {"acc": accession, "targ": "self", "form": "text", "view": "brief"})
    if kind == "biorxiv":
        return "https://api.biorxiv.org/details/biorxiv/" + accession
    return "https://www.ebi.ac.uk/ena/portal/api/filereport?" + urlencode({
        "accession": accession, "result": "read_run", "fields": "study_accession,run_accession", "format": "tsv"})

def metadata(kind, accession, payload):
    text = payload.decode("utf-8-sig")
    if kind == "geo":
        lines = text.splitlines()
        def values(key):
            prefix = key + " = "
            return [line[len(prefix):] for line in lines if line.startswith(prefix)]
        if values("^SERIES") != [accession] or len(values("!Series_title")) != 1:
            raise ValueError(f"Unexpected GEO record for {accession}")
        ids = values("!Series_sample_id")
        if not ids or len(set(ids)) != len(ids) or not all(re.fullmatch(r"GSM\d+", i) for i in ids):
            raise ValueError(f"Invalid sample listing for {accession}")
        return {"title": values("!Series_title")[0], "samples": ids,
                "files": values("!Series_supplementary_file"), "relations": values("!Series_relation")}
    if kind == "biorxiv":
        items = [r for r in json.loads(text)["collection"] if r["doi"] == accession and str(r["version"]) == "1"]
        if len(items) != 1:
            raise ValueError(f"Expected exactly one v1 record for {accession}")
        return {k: items[0][k] for k in ("title", "doi", "date", "version")}
    rows = csv.DictReader(io.StringIO(text), delimiter="\t")
    if sorted(rows.fieldnames or []) != ["run_accession", "study_accession"]:
        raise ValueError("ENA response is not a run report")
    runs = []
    for row in rows:
        if row["study_accession"] != accession or not re.fullmatch(r"[DES]RR\d+", row["run_accession"]):
            raise ValueError(f"Unexpected ENA study/run for {accession}")
        runs.append(row["run_accession"])
    return {"runs": runs}

def capture(paper, destination):
    if destination.exists():
        raise FileExistsError("Choose a fresh snapshot path to preserve the previous capture.")
    records = []
    for kind, accession, _, _ in SOURCES[paper]:
        url = address(kind, accession)
        request = Request(url, headers={"User-Agent": "Ravel-paper-source-intake/1.0"})
        with urlopen(request, timeout=40) as response:
            payload = response.read(4_000_001)
        if len(payload) > 4_000_000:
            raise ValueError(f"Metadata exceeds size limit for {accession}")
        fields = metadata(kind, accession, payload)
        records.append({"source": accession, "url": url, "retrieved": datetime.now(timezone.utc).isoformat(),
                        "response_sha256": hashlib.sha256(payload).hexdigest(), "fields": fields})
    with destination.open("x", encoding="utf-8", newline="\n") as out:
        json.dump({"paper": paper, "records": records}, out, indent=2, ensure_ascii=False)
        out.write("\n")

def qualify(paper, snapshot_path, output):
    snapshot = json.loads(snapshot_path.read_text(encoding="utf-8"))
    expected = SOURCES[paper]
    if snapshot["paper"] != paper or [r["source"] for r in snapshot["records"]] != [s[1] for s in expected]:
        raise ValueError("Snapshot has unexpected paper or source identifiers")
    with (output / "source_map.tsv").open("x", encoding="utf-8", newline="") as out:
        writer = csv.writer(out, delimiter="\t", lineterminator="\n")
        writer.writerow(["source", "assay", "record_status", "observed_record", "analytical_scope", "request_url"])
        for (kind, accession, assay, scope), record in zip(expected, snapshot["records"], strict=True):
            if record["url"] != address(kind, accession) or not re.fullmatch(r"[0-9a-f]{64}", record["response_sha256"]):
                raise ValueError(f"Unexpected origin or fingerprint for {accession}")
            fields = record["fields"]
            if kind == "geo":
                observed = fields["samples"] + fields["files"] + fields["relations"]
            elif kind == "biorxiv":
                observed = [f"{fields['doi']} v{fields['version']} ({fields['date']}) {fields['title']}"]
            else:
                observed = fields["runs"]
            for item in observed or ["No public runs returned by this ENA query on the snapshot date"]:
                writer.writerow([accession, assay, "listed" if observed else "empty_run_listing", item, scope, record["url"]])

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    for mode in ("capture", "qualify"):
        command = modes.add_parser(mode)
        command.add_argument("paper", choices=SOURCES)
        command.add_argument("snapshot", type=Path)
        if mode == "qualify":
            command.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.mode == "capture":
        capture(args.paper, args.snapshot)
    else:
        qualify(args.paper, args.snapshot, args.output)
