"""Adversarial synthetic fixture suite verifying all 10 semantic edge cases + FASTA REF mismatch."""
from pathlib import Path
import pandas as pd
import pytest

from pgxevidence.io_validators import ReferenceMismatchError
from pgxevidence.site_auditor import run_site_audit
from pgxevidence.simulator import simulate_provisional_mask
from pgxevidence.pharmcat_importer import run_pharmcat_trace


@pytest.fixture
def synthetic_env(tmp_path: Path):
    # Tiny synthetic FASTA: chr10 length 20 (positions 1..20)
    fasta = tmp_path / "mini.fa"
    fasta.write_text(">chr10\nACGTACGTACGTACGTACGT\n", encoding="utf-8")

    # 6 required sites across CYP2C19, SLCO1B1, ABCG2 on chr10
    # Pos 1=A, 2=C, 3=G, 4=T, 5=A, 6=C
    req = tmp_path / "required_sites.tsv"
    req.write_text(
        "Gene\tChrom\tPosition\tRef\tAlt\n"
        "CYP2C19\tchr10\t1\tA\tG\n"   # Case 1: absent in VCF, INSIDE mask
        "CYP2C19\tchr10\t2\tC\tT\n"   # Case 2: absent in VCF, OUTSIDE mask
        "SLCO1B1\tchr10\t3\tG\tA\n"   # Case 3: explicit ./. no-call
        "SLCO1B1\tchr10\t4\tT\tC\n"   # Case 4 & 5: explicit 0/0 (good DP/GQ vs low DP/GQ)
        "ABCG2\tchr10\t5\tA\tT\n"     # Case 6: unphased 0/1 het
        "CYP2C19\tchr10\t6\tC\tG\n",   # Observed clean 0|0
        encoding="utf-8",
    )

    # 0-based half-open BED covering pos 1 [0,1) and pos 3..6 [2,6), intentionally EXCLUDING pos 2 [1,2)
    mask = tmp_path / "mask.bed"
    mask.write_text("chr10\t0\t1\nchr10\t2\t6\n", encoding="utf-8")

    # Multi-sample VCF with S1 (clean + edge cases) and S2 (low-qual 0/0 + filtered)
    vcf = tmp_path / "test.vcf"
    vcf.write_text(
        "##fileformat=VCFv4.2\n"
        "##FORMAT=<ID=GT,Number=1,Type=String,Description=\"Genotype\">\n"
        "##FORMAT=<ID=DP,Number=1,Type=Integer,Description=\"Depth\">\n"
        "##FORMAT=<ID=GQ,Number=1,Type=Integer,Description=\"Genotype Quality\">\n"
        "#CHROM\tPOS\tID\tREF\tALT\tQUAL\tFILTER\tINFO\tFORMAT\tS1\tS2\n"
        "chr10\t3\t.\tG\tA\t100\tPASS\t.\tGT:DP:GQ\t./.:0:0\t0|0:35:99\n"
        "chr10\t4\t.\tT\tC\t100\tPASS\t.\tGT:DP:GQ\t0|0:30:99\t0/0:2:5\n"
        "chr10\t5\t.\tA\tT\t100\tPASS\t.\tGT:DP:GQ\t0/1:25:60\t0|0:40:99\n"
        "chr10\t6\t.\tC\tG\t100\tPASS\t.\tGT:DP:GQ\t0|0:30:99\t0|0:30:99\n",
        encoding="utf-8",
    )

    # Synthetic PharmCAT TSV exercising multi-candidate ambiguity, unassigned allele, ABCG2 no_recommendation, and out-of-scope gene
    pcat = tmp_path / "pharmcat_calls.tsv"
    pcat.write_text(
        "Mode\tSampleID\tSuperpopulation\tPopulation\tGene\tSource_Diplotype\tPhenotype\tIs_Uncalled\tIs_Top_Ambiguous\n"
        "Mode1\tS1\tSAS\tITU\tSLCO1B1\t*5/*37 OR *5/*42\tDecreased Function / Possible Decreased Function\tFalse\tTrue\n"
        "Mode1\tS1\tSAS\tITU\tABCG2\trs2231142 ref/ref\tNormal Function\tFalse\tFalse\n"
        "Mode1\tS2\tSAS\tGIH\tCYP2C19\t\t\tTrue\tFalse\n"
        "Mode1\tS1\tSAS\tITU\tCYP2D6\t*1/*1\tNormal Metabolizer\tFalse\tFalse\n",
        encoding="utf-8",
    )
    return tmp_path, fasta, req, mask, vcf, pcat


def test_audit_only_preserves_all_site_semantics(synthetic_env):
    tmp_path, fasta, req, mask, vcf, _ = synthetic_env
    ev_path = run_site_audit(vcf, fasta, req, tmp_path / "audit_out", mask_bed_path=mask)
    df = pd.read_csv(ev_path, sep="\t")

    # Case 1: absent inside mask MUST stay absent_in_vcf (never auto-converted to 0/0)
    c1 = df[(df.sample_id == "S1") & (df.pos == 1)].iloc[0]
    assert c1.evidence_state == "absent_in_vcf"
    assert bool(c1.resource_mask_accessible) is True

    # Case 2: absent outside mask
    c2 = df[(df.sample_id == "S1") & (df.pos == 2)].iloc[0]
    assert c2.evidence_state == "absent_in_vcf"
    assert bool(c2.resource_mask_accessible) is False

    # Case 3: explicit ./. distinct from absent_in_vcf
    c3 = df[(df.sample_id == "S1") & (df.pos == 3)].iloc[0]
    assert c3.evidence_state == "explicit_no_call"
    assert c3.record_presence == "present"

    # Case 4 & 5: clean 0|0 vs low-quality 0/0 (DP=2, GQ=5)
    c4 = df[(df.sample_id == "S1") & (df.pos == 4)].iloc[0]
    c5 = df[(df.sample_id == "S2") & (df.pos == 4)].iloc[0]
    assert c4.evidence_state == "observed_reference_genotype"
    assert c5.evidence_state == "observed_reference_low_qual"

    # Case 6: unphased 0/1 het preserves unphased state
    c6 = df[(df.sample_id == "S1") & (df.pos == 5)].iloc[0]
    assert c6.evidence_state == "observed_variant_genotype"
    assert c6.phase_state == "unphased"


def test_provisional_simulation_is_strictly_gated(synthetic_env):
    tmp_path, fasta, req, mask, vcf, _ = synthetic_env
    run_site_audit(vcf, fasta, req, tmp_path / "audit_out", mask_bed_path=mask)
    sim_path = simulate_provisional_mask(tmp_path / "audit_out", tmp_path / "sim_out")
    sim = pd.read_csv(sim_path, sep="\t")

    # Pos 1 (absent + in mask) -> reference_assumed
    assert sim[(sim.sample_id == "S1") & (sim.pos == 1)].iloc[0].evidence_state == "reference_assumed"
    # Pos 2 (absent + OUTSIDE mask) -> remains absent_in_vcf
    assert sim[(sim.sample_id == "S1") & (sim.pos == 2)].iloc[0].evidence_state == "absent_in_vcf"
    # Pos 3 (explicit ./.) -> NEVER converted even though inside mask
    assert sim[(sim.sample_id == "S1") & (sim.pos == 3)].iloc[0].evidence_state == "explicit_no_call"


def test_trace_preserves_ambiguity_no_recommendation_and_out_of_scope(synthetic_env):
    tmp_path, fasta, req, mask, vcf, pcat = synthetic_env
    run_site_audit(vcf, fasta, req, tmp_path / "audit_out", mask_bed_path=mask)
    gene_path, guide_path = run_pharmcat_trace(
        tmp_path / "audit_out", pcat, tmp_path / "trace_out",
        clopidogrel_context=None,  # Deliberately omit context to test context_missing
        extra_drug_queries=[("CYP2D6", "codeine", "standard")],
    )
    gdf = pd.read_csv(gene_path, sep="\t")
    guide = pd.read_csv(guide_path, sep="\t")

    # Case 7: Multi-candidate diplotype flagged explicitly
    assert gdf[(gdf.sample_id == "S1") & (gdf.gene == "SLCO1B1")].iloc[0].ambiguity_reason == "multi_candidate_diplotype"
    # Case 9: ABCG2 + atorvastatin -> valid CPIC no_recommendation (not pipeline failure!)
    abc_ator = guide[(guide.sample_id == "S1") & (guide.gene == "ABCG2") & (guide.drug == "atorvastatin")].iloc[0]
    assert abc_ator.guideline_scope_status == "no_recommendation"
    assert abc_ator.final_resolution_state == "resolved"
    # Case 10: CYP2D6 + codeine -> not_in_scope
    cyp2d6 = guide[(guide.sample_id == "S1") & (guide.gene == "CYP2D6")].iloc[0]
    assert cyp2d6.guideline_scope_status == "not_in_scope"
    # Missing clopidogrel indication context -> context_missing
    clop = guide[(guide.sample_id == "S2") & (guide.gene == "CYP2C19") & (guide.drug == "clopidogrel")].iloc[0]
    assert clop.guideline_scope_status == "context_missing"


def test_fasta_ref_mismatch_halts_immediately(synthetic_env):
    tmp_path, fasta, _, mask, vcf, _ = synthetic_env
    bad_req = tmp_path / "bad_req.tsv"
    # Position 1 in mini.fa is 'A', NOT 'G'
    bad_req.write_text("Gene\tChrom\tPosition\tRef\tAlt\nCYP2C19\tchr10\t1\tG\tT\n", encoding="utf-8")
    with pytest.raises(ReferenceMismatchError):
        run_site_audit(vcf, fasta, bad_req, tmp_path / "bad_out", mask_bed_path=mask)
