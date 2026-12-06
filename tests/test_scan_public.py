"""The publication gate's rule against references a public reader cannot follow.

A gate that matches families it was told about is only as good as the list. The
classification test is what keeps the list current: a new identifier family in the
internal sources fails it until someone decides, on the record, whether it is gated.
"""
import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import scan_public



def test_classification_lists_are_consistent():
    gated = set(scan_public.GATED_FAMILIES)
    assert not gated & set(scan_public.NOT_GATED)
    assert len(gated) == len(scan_public.GATED_FAMILIES), "a family is listed twice"
    for ident in scan_public.ALLOWED_IDENTIFIERS:
        # An allowance outside a gated family exempts nothing and hides a mistake.
        assert ident.rsplit("-", 1)[0] in gated, ident


def test_the_published_editions_pass_the_whole_gate():
    files = sorted((ROOT / "public").glob("*.md"))
    assert len(files) >= 2
    for f in files:
        assert scan_public.scan(f) == [], f.name


def _hits(tmp_path, text):
    p = tmp_path / "probe.md"
    p.write_text(f"The rule is stated in {text} for this case.\n")
    return scan_public.scan(p)


@pytest.mark.parametrize("planted", [
    # Pointers into companion documents that are NOT published here.
    "RAI §6.1", "RA-02", "CR-04", "CH-03", "WP-02", "CONSIST-01", "F-GOV-02", "IFX-01",
])
def test_planted_unpublished_reference_is_refused(tmp_path, planted):
    labels = {h[0] for h in _hits(tmp_path, planted)}
    assert "unpublished reference" in labels, planted


@pytest.mark.parametrize("allowed", [
    "GPT-4.1", "C-634/21", "CWE-79", "the Harness Specification", "a 30 sec timeout",
    "ISO/IEC 42001:2023", "EU-27", "Microsoft RAI Goal A1",
    # Published in this repository, so a reader can follow them.
    "HRN-11", "SEC §5", "VC-07", "W0-16", "VCS", "HS §11", "PROTO-INV-07", "CONSIST-EXT-02",
])
def test_allowed_text_passes(tmp_path, allowed):
    assert _hits(tmp_path, allowed) == [], allowed


@pytest.mark.parametrize("planted,label", [
    ("Example Firm", "employer name"), ("ExampleSystemA", "internal system"),
    ("Example Competitor B", "market/competitor"), ("NOT FOR DISTRIBUTION", "internal marking"),
])
def test_planted_identifying_content_is_refused(tmp_path, planted, label):
    """The placeholder lists still refuse: proves each identifying rule class can fail."""
    labels = {h[0] for h in _hits(tmp_path, planted)}
    assert label in labels, planted
