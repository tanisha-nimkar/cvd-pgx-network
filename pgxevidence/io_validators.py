"""Input validation contract: FASTA checksum, REF concordance, BED intervals, VCF semantics."""
from __future__ import annotations
import gzip
import hashlib
import shutil
import subprocess
from pathlib import Path


class ReferenceMismatchError(ValueError):
    """Raised when VCF/required-site REF base disagrees with the verified reference FASTA."""


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def open_text_maybe_gz(path: Path):
    with path.open("rb") as probe:
        magic = probe.read(2)
    if magic == b"\x1f\x8b":
        return gzip.open(path, "rt", encoding="utf-8")
    return path.open("r", encoding="utf-8")


class FastaValidator:
    """Validates reference bases using samtools faidx (fast for GRCh38) or pure Python for small FASTAs."""

    def __init__(self, fasta_path: Path):
        self.fasta_path = Path(fasta_path)
        if not self.fasta_path.exists():
            raise FileNotFoundError(f"Reference FASTA not found: {self.fasta_path}")
        self.fai_path = Path(str(self.fasta_path) + ".fai")
        self._use_samtools = bool(shutil.which("samtools") and self.fai_path.exists())
        self._seqs: dict[str, str] = {}
        if not self._use_samtools:
            self._load_in_memory()

    def _load_in_memory(self) -> None:
        chrom = None
        chunks: list[str] = []
        with open_text_maybe_gz(self.fasta_path) as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                if line.startswith(">"):
                    if chrom is not None:
                        self._seqs[chrom] = "".join(chunks).upper()
                    chrom = line[1:].split()[0]
                    chunks = []
                else:
                    chunks.append(line)
            if chrom is not None:
                self._seqs[chrom] = "".join(chunks).upper()

    def fetch_seq(self, chrom: str, pos_1based: int, length: int = 1) -> str:
        end_1based = pos_1based + length - 1
        if self._use_samtools:
            region = f"{chrom}:{pos_1based}-{end_1based}"
            res = subprocess.run(
                ["samtools", "faidx", str(self.fasta_path), region],
                capture_output=True, text=True, check=False,
            )
            if res.returncode != 0:
                raise ReferenceMismatchError(f"Contig/region {region} not found in {self.fasta_path}: {res.stderr.strip()}")
            seq = "".join(l.strip() for l in res.stdout.splitlines() if not l.startswith(">")).upper()
            if len(seq) != length:
                raise ReferenceMismatchError(f"Region {region} returned length {len(seq)}, expected {length}")
            return seq
        if chrom not in self._seqs:
            raise ReferenceMismatchError(f"Contig '{chrom}' not present in {self.fasta_path}")
        seq = self._seqs[chrom][pos_1based - 1 : end_1based]
        if len(seq) != length:
            raise ReferenceMismatchError(f"Coordinate {chrom}:{pos_1based}-{end_1based} out of bounds")
        return seq

    def assert_ref_matches(self, chrom: str, pos_1based: int, expected_ref: str) -> None:
        observed = self.fetch_seq(chrom, pos_1based, len(expected_ref))
        if observed != expected_ref.upper():
            raise ReferenceMismatchError(
                f"REF mismatch at {chrom}:{pos_1based}: expected '{expected_ref.upper()}' "
                f"but FASTA contains '{observed}'."
            )


def inspect_vcf_header(vcf_path: Path) -> dict:
    """Parses VCF header to classify vcf_type and extract sample IDs and FORMAT definitions."""
    samples: list[str] = []
    has_non_ref = False
    format_fields: set[str] = set()
    fileformat = "unknown"

    with open_text_maybe_gz(vcf_path) as fh:
        for line in fh:
            if line.startswith("##fileformat="):
                fileformat = line.strip().split("=", 1)[1]
            elif line.startswith("##ALT=<ID=NON_REF") or line.startswith("##ALT=<ID=<NON_REF>") or line.startswith("##GVCFBlock"):
                has_non_ref = True
            elif line.startswith("##FORMAT=<ID="):
                fid = line.split("ID=", 1)[1].split(",", 1)[0]
                format_fields.add(fid)
            elif line.startswith("#CHROM"):
                parts = line.rstrip("\n").split("\t")
                samples = parts[9:] if len(parts) > 9 else []
                break

    if has_non_ref:
        vcf_type = "gvcf"
    elif len(samples) == 1:
        vcf_type = "single_sample_variant_only"
    else:
        vcf_type = "multi_sample_vcf"

    return {
        "fileformat": fileformat,
        "vcf_type": vcf_type,
        "sample_count": len(samples),
        "samples": samples,
        "format_fields": sorted(format_fields),
    }


def load_bed_intervals(bed_path: Path | None) -> dict[str, list[tuple[int, int]]]:
    """Loads 0-based half-open [start, end) BED intervals keyed by contig."""
    intervals: dict[str, list[tuple[int, int]]] = {}
    if bed_path is None:
        return intervals
    with open_text_maybe_gz(bed_path) as fh:
        for line in fh:
            if not line.strip() or line.startswith(("#", "track", "browser")):
                continue
            parts = line.rstrip("\n").split("\t")
            chrom, start, end = parts[0], int(parts[1]), int(parts[2])
            intervals.setdefault(chrom, []).append((start, end))
    for chrom in intervals:
        intervals[chrom].sort()
    return intervals


def is_pos_in_bed(chrom: str, pos_1based: int, intervals: dict[str, list[tuple[int, int]]]) -> bool:
    """Exact 1-based VCF pos -> 0-based half-open [pos-1, pos) containment check via binary search."""
    spans = intervals.get(chrom)
    if not spans:
        return False
    target_start = pos_1based - 1
    lo, hi = 0, len(spans) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        s, e = spans[mid]
        if s <= target_start and pos_1based <= e:
            return True
        if target_start < s:
            hi = mid - 1
        else:
            lo = mid + 1
    return False
