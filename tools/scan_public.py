#!/usr/bin/env python3
"""The publication gate: refuse to publish anything carrying identifying content.

Public showcase copy: the identifying-content patterns below are placeholders
(Example Firm, ExampleSystemA, ...). The author keeps the real lists privately; the
mechanism, the rule classes and the unpublished-reference logic are unchanged.

This is an ENFORCING mechanism in the SDD's sense (A2) — it can refuse. Reading a
document and judging it clean is a GUIDING mechanism, and the SDD's own rule is that
a guiding mechanism must never be the only thing between a hazard and an outcome.
Publication is irreversible, so the hazard is real.

Usage:  python3 tools/scan_public.py <file-or-dir> [...]
Exit 0 only if every scanned file is clean.

ALLOWED names are public third-party products and standards bodies — a best-practices
document has to be able to say "Databricks" or "NIST". They are listed explicitly so
that the allowance is a decision on the record, not an accident of the regex.
"""
import re, sys, pathlib

# Identifying content. Publication is blocked on any hit.
FORBIDDEN = {
    "employer name":        r"Example\s*Firm|\bEXF\b",
    "internal system":      r"\bExampleSystemA\b|\bExampleSystemB\b",
    "business line":        r"Example Business Line",
    "internal role/body":   r"Example Internal Role",
    "internal locus":       r"governed Example Firm|the governed .{0,20}repository",
    "market/competitor":    r"Example Competitor A|Example Competitor B",
    # Document MARKINGS, not the English adjective. "Those documents are internal
    # and are cited here by title only" is ordinary prose and must not block.
    "internal marking":     r"FOR INTERNAL REVIEW|NOT FOR DISTRIBUTION|not for external distribution"
                            r"|internal only|Example Firm internal|INTERNAL\s*[·•|]",
    "reviewer scaffolding": r"Note to reviewers|Items flagged for decision before external publication|For internal peers|Review questions",
}

# References a public reader cannot follow: a requirement identifier, or a pointer, into a
# document that is not published. The first public edition of the method passed every
# rule above and still carried 15 identifiers of the omitted worked example -- citations
# that look authoritative and lead nowhere. By November 2026 the internal CRISP-AG and SDD
# Part A cited the companion specifications by identifier ~200 times, and nothing here
# looked for it. A pattern gate only refuses what it was told to look for, so the
# families are listed here, as a decision on the record. tests/test_scan_public.py fails
# when a family appears in the internal sources that is in neither list below.
GATED_FAMILIES = (
    # Families of companion documents NOT published in this repository (the Responsible AI
    # Standard, the adoption plan, change sets and registers). Every family the seven
    # published papers use is defined in one of them, so none is listed here.
    "CA", "CA-D5", "CH", "CONSIST", "CR", "CTL", "EX", "F-CUR", "F-GOV", "F-HS", "F-SEC",
    "GC", "HS", "IFX", "INT", "PS", "RA", "RAI", "SD", "W8", "W9", "WF", "WP",
)
# Families found in the internal sources that are deliberately NOT gated. Single-letter
# prefixes are never gated (C-634/21 is a CJEU case number, D-01 a decision row).
NOT_GATED = {
    "CWE": "MITRE weakness identifiers -- a public catalogue a reader can look up",
    "GPT": "model names (GPT-4.1) -- a public product",
    "GV":  "NIST AI 600-1 action identifiers (GV-6.1-001) -- a public standard",
    "AO":  "USPAP Advisory Opinion numbers; the domain-instrument rule already refuses USPAP",
    "EU":  "collides with ordinary usage (EU-27); the jurisdiction rows it names are in the PRD Standard only",
    "US":  "collides with ordinary usage (US-101); the jurisdiction rows it names are in the PRD Standard only",
}
# Exact identifiers allowed inside a gated family. The method states its notation with
# these three as examples; the reader is shown a format, not sent to look anything up.
ALLOWED_IDENTIFIERS: set = set()   # the method's notation examples are now in published families


def _unpublished_reference() -> str:
    fams = "|".join(re.escape(f) for f in sorted(GATED_FAMILIES, key=len, reverse=True))
    allow = "|".join(re.escape(i) for i in sorted(ALLOWED_IDENTIFIERS))
    # (?<![\w-]) anchors at the start of the identifier, so INV-03 inside the allowed
    # PROTO-INV-03 is not a second match. (?-i:) because scan() matches case-insensitively
    # and these are upper-case tokens: "a 30 sec timeout" is not the security specification.
    # Only exempt allowed identifiers when there are any: an empty alternation makes
    # (?!(?:)\b) a lookahead that matches everywhere, which silently refuses nothing.
    exempt = rf"(?!(?:{allow})\b)" if allow else ""
    ident = rf"(?<![\w-]){exempt}(?:{fams})-\d{{1,3}}[a-z]?\b"
    # Section pointers into the unpublished Responsible AI Standard. The Harness, Security
    # and Vendor Control specifications are published here, so HS, SEC and VCS are allowed.
    abbrev = r"(?<![\w-])RAI\s*§"   # "Microsoft RAI" (a public standard) is fine; a section pointer is not
    return rf"(?-i:{ident}|{abbrev})"


FORBIDDEN["unpublished reference"] = _unpublished_reference()

# Public third parties a best-practices document may legitimately name.
ALLOWED = re.compile(
    r"Databricks|Unity Catalog|Unity Gateway|Agent Bricks|Mosaic AI|MLflow|Delta\b"
    r"|Anthropic|Claude|OpenAI|Microsoft|Entra|Azure|AWS|Google"
    r"|NIST|ISO/IEC|OWASP|EU AI Act|GDPR|CSA|IMDA|PCAOB|AICPA|RICS|USPAP|FASB|IASB|FCRA|CJEU|EDPB",
    re.I)

def scan(path: pathlib.Path):
    text = path.read_text(errors="replace")
    hits = []
    for label, pattern in FORBIDDEN.items():
        for m in re.finditer(pattern, text, re.I):
            line = text.count("\n", 0, m.start()) + 1
            ctx = text[max(0, m.start()-60):m.end()+60].replace("\n", " ")
            hits.append((label, m.group(0), line, ctx))
    return hits

def main(argv):
    targets = []
    for a in argv:
        p = pathlib.Path(a)
        if p.is_dir():
            targets += [f for f in sorted(p.rglob("*")) if f.suffix in {".md", ".yaml", ".yml", ".txt"}]
        elif p.exists():
            targets.append(p)
    if not targets:
        print("FAIL: nothing to scan -- the gate is not running", file=sys.stderr)
        return 1

    total = 0
    for f in targets:
        hits = scan(f)
        if hits:
            total += len(hits)
            print(f"\nBLOCKED  {f}  ({len(hits)} hit(s))")
            for label, tok, line, ctx in hits[:12]:
                print(f"    L{line:<6} [{label}] {tok!r}")
                print(f"            …{ctx.strip()[:110]}…")
            if len(hits) > 12:
                print(f"    … and {len(hits)-12} more")
        else:
            print(f"clean    {f}")

    print(f"\nscanned {len(targets)} file(s); {total} blocking hit(s)")
    if total:
        print("FAIL: identifying content present -- not publishable", file=sys.stderr)
        return 1
    print("PASS: no identifying content found")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
