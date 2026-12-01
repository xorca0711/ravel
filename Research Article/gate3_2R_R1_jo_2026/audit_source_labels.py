"""Read submitter and archive labels without extracting expression measurements."""
import csv
import gzip
import re
import sys
from pathlib import Path
from xml.etree import ElementTree

FIELDS = (
    "gsm", "biosample", "srx", "srr", "geo_title", "geo_library",
    "geo_matrix_column", "submitted_fastq", "submitted_fastq_md5",
    "condition_from_title", "condition_from_filename", "condition_agrees",
    "replicate_from_title", "replicate_from_filename", "replicate_agrees",
)


def condition_title(title):
    if "left in medium" in title:
        return "medium"
    if "anti-NKp46 and anti-NKG2D" in title:
        return "NKp46_NKG2D"
    if "anti-NKp46 and anti-DNAM-1" in title:
        return "NKp46_DNAM1"
    if "vehicle" in title.lower():
        return "vehicle"
    if "ionomycin" in title.lower():
        return "ionomycin"
    raise ValueError(f"Unrecognized GEO title {title}")


def parse_file(name):
    receptor = re.fullmatch(r"WT([123])_(medium|NKp46_DNAM1_Ab|NKp46_NKG2D_Ab)\.fastq\.gz", name)
    if receptor:
        return receptor[2].removesuffix("_Ab"), int(receptor[1]), name.removesuffix(".fastq.gz")
    iono = re.fullmatch(r"(vehicle|iono)_00([123])\.fastq\.gz", name)
    if iono:
        condition, replicate = iono.groups()
        return ("vehicle" if condition == "vehicle" else "ionomycin",
                int(replicate), ("V" if condition == "vehicle" else "I") + replicate)
    raise ValueError(f"Unexpected original filename {name}")


def only(values, label):
    if len(values) != 1:
        raise ValueError(f"Expected one {label}, found {len(values)}")
    return values[0]


def audit(soft, sra, receptor_tpm, iono_tpm, destination):
    headers = {}
    for name, path in [("receptor", receptor_tpm), ("iono", iono_tpm)]:
        with gzip.open(path, "rt", encoding="utf-8-sig") as matrix:
            headers[name] = next(csv.reader(matrix))
    archive = {}
    with gzip.open(sra, "rb") as handle:
        packages = ElementTree.parse(handle).findall("EXPERIMENT_PACKAGE")
    for pkg in packages:
        gsm = pkg.findtext("./EXPERIMENT/DESIGN/LIBRARY_DESCRIPTOR/LIBRARY_NAME")
        if gsm in archive:
            raise ValueError(f"Duplicate SRA experiment for {gsm}")
        archive[gsm] = pkg
    expected = {f"GSM{n}" for n in (*range(9842575, 9842581), *range(9842584, 9842593))}
    seen = set()
    with gzip.open(soft, "rt", encoding="utf-8") as handle:
        records = handle.read().split("^SAMPLE = ")[1:]
    with (destination / "sample_keys.tsv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(FIELDS)
        for record in records:
            gsm = record.splitlines()[0].strip()
            if gsm not in expected:
                continue
            if gsm in seen:
                raise ValueError(f"Duplicate GEO record for {gsm}")
            seen.add(gsm)
            title = only(re.findall(r"^!Sample_title = (.+)$", record, re.M), "title")
            matrix_col = only(re.findall(r"^!Sample_description = Column name in [^:]+: (.+)$", record, re.M), "matrix column").strip()
            library = only(re.findall(r"^!Sample_description = Library name: (.+)$", record, re.M), "GEO library")
            srx = only(re.findall(r"term=(SRX\d+)\b", record), "experiment ID")
            biosample = only(re.findall(r"/biosample/(SAMN\d+)", record), "BioSample")
            pkg = archive[gsm]
            if pkg.find("EXPERIMENT").get("accession") != srx or pkg.findtext("./SAMPLE/IDENTIFIERS/EXTERNAL_ID[@namespace='BioSample']") != biosample:
                raise ValueError(f"Cross-archive mismatch for {gsm}")
            run = only(pkg.findall("./RUN_SET/RUN"), "run")
            source = only(run.findall(".//SRAFile[@supertype='Original']"), "original file")
            name = source.attrib["filename"]
            from_file, file_rep, normalized = parse_file(name)
            matrix = "receptor" if name.startswith("WT") else "iono"
            if normalized != matrix_col or headers[matrix].count(matrix_col) != 1:
                raise ValueError(f"Original file / TPM column mismatch for {gsm}")
            title_rep = int(only(re.findall(r"biol rep (\d+)", title), "replicate"))
            from_title = condition_title(title)
            writer.writerow((gsm, biosample, srx, run.attrib["accession"], title, library,
                             matrix_col, name, source.attrib["md5"], from_title, from_file,
                             str(from_title == from_file).lower(), title_rep, file_rep,
                             str(title_rep == file_rep).lower()))
    if seen != expected:
        raise ValueError(f"Missing samples {sorted(expected - seen)}")


if __name__ == "__main__":
    audit(*(Path(arg) for arg in sys.argv[1:]))
