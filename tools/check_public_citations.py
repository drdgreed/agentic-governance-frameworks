#!/usr/bin/env python3
"""Check 9: every numeric citation in a published document resolves to a bibliography.

This check exists because the first published edition of the method carried 52
citations across 34 distinct references and no References section at all -- the
bibliography sat outside the part that was extracted. The publication gate did not
catch it, because the gate looks for identifying content, not for whether the document
makes sense to a reader.

A citation pointing at nothing is the same defect class as a requirement identifier
pointing at an omitted document: the text looks authoritative and the reader cannot
follow it.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
fail = []

def cited_numbers(text):
    nums = set()
    # Escaped (\[22\], the derived editions) or plain ([22], the site papers); not a link [x](y).
    for c in re.findall(r'\\?\[(\d+(?:[,–\-]\s*\d+)*)\\?\](?!\()', text):
        parts = [x.strip() for x in re.split(r'[,–\-]', c)]
        # "confidence must lie in \[0, 1\]" is a mathematical interval, not a
        # citation. No bibliography entry is numbered 0, so a bracket group
        # containing 0 is an interval and is skipped whole.
        if "0" in parts:
            continue
        for part in parts:
            if part.isdigit():
                nums.add(int(part))
    for a, b in re.findall(r'\\?\[(\d+)\s*[–\-]\s*(\d+)\\?\](?!\()', text):
        nums.update(range(int(a), int(b) + 1))
    return nums

def bibliography(text):
    """The References section, up to the next heading -- appendices after it may hold
    their own numbered lists, which are not bibliography entries. None if absent."""
    m = re.search(r'(?m)^\*\*References\*\*\s*$|^#{1,3}\s*References\s*$', text)
    if not m:
        return None
    tail = text[m.end():]
    nxt = re.search(r'(?m)^#{1,6}\s', tail)
    return tail[:nxt.start()] if nxt else tail

def listed_numbers(text):
    tail = bibliography(text)
    if tail is None:
        return None
    # Two bibliography styles appear across these documents:
    #   "1. Author, ..."      (numbered list)
    #   "\[1\] Author, ..."   (bracketed, as CRISP-AG uses)
    nums = {int(x.group(1)) for x in re.finditer(r'(?m)^(\d{1,2})\.\s+\S', tail)}
    nums |= {int(x.group(1)) for x in re.finditer(r'(?m)^\\\[(\d{1,2})\\\]\s+\S', tail)}
    return nums

def main():
    checked = 0
    for md in sorted((ROOT / "public").glob("*.md")):
        text = md.read_text(encoding="utf-8")
        cites = cited_numbers(text)
        if not cites:
            print(f"  ok      {md.name}: no numeric citations")
            continue
        checked += 1
        listed = listed_numbers(text)
        if listed is None:
            msg = f"{md.name}: {len(cites)} citation(s) but NO References section"
            print(f"  FAIL    {msg}"); fail.append(msg); continue
        # A bibliography entry must look like a citation. This check exists because the
        # generator once extracted numbered items from the WHOLE source document, and a
        # worked example's numbered walkthrough won entries 1-6 -- six steps of an
        # omitted operating procedure shipped as references. Citation integrity passed
        # throughout: the numbers all resolved. They resolved to prose.
        CITEY = re.compile(r'arXiv|doi|\bet al|Regulation|\bAct\b|ISO|NIST|IEEE|PCAOB|AICPA'
                           r'|documentation|Documentation|Press|Journal|Report|Blog|Inc\.|LLP'
                           r'|standards|Standards|\b(19|20)\d\d\b'
                           # the site papers' style: Org. [*Title*](https://...) -- an italic title or a URL
                           r'|https?://|\*[^*\n]{3,}\*', re.I)
        prose = []
        tail2 = bibliography(text)
        # An entry ends at the next entry, not only at a blank line: the site papers list
        # entries back to back, and entry 1 would otherwise swallow the whole bibliography.
        for em in re.finditer(r'(?m)^\\?\[?(\d{1,2})\\?[.\]]\s+(.+?)(?=\n\\?\[?\d{1,2}\\?[.\]]\s|\n\n|\Z)', tail2, re.S):
            body = " ".join(em.group(2).split())
            if not CITEY.search(body):
                prose.append((int(em.group(1)), body[:70]))
        if prose:
            msg = (f"{md.name}: {len(prose)} bibliography entry(ies) do not look like "
                   f"citations: {[n for n, _ in prose]}")
            print(f"  FAIL    {msg}")
            for n, b in prose[:4]:
                print(f"            [{n}] {b}…")
            fail.append(msg)

        dangling = sorted(cites - listed)
        orphan = sorted(listed - cites)
        if dangling:
            msg = f"{md.name}: cited but not listed: {dangling}"
            print(f"  FAIL    {msg}"); fail.append(msg)
        else:
            print(f"  ok      {md.name}: {len(cites)} citation(s), all resolve"
                  + (f" ({len(orphan)} listed-but-uncited)" if orphan else ""))

    if checked == 0:
        print("  FAIL    no document with citations was checked -- check is not running")
        return 1
    return 1 if fail else 0

if __name__ == "__main__":
    sys.exit(main())
