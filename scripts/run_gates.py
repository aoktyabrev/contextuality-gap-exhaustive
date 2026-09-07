#!/usr/bin/env python3
"""The gate roster for the manuscripts, printed by name and then run.

    .venv/bin/python scripts/run_gates.py            # run every gate
    .venv/bin/python scripts/run_gates.py --list     # print the roster and stop

WHY THIS FILE EXISTS.  "All gates green" was reported three times in this campaign
against three different sets of checks, because the set lived in whoever was running it
rather than in the repository.  From now on the roster is here, it is printed by name on
every run, and a report that says the gates passed without naming them is not accepted.

WHAT IS A GATE HERE.  Something that (a) can fail on the current tree, (b) names the
concrete bug it catches, and (c) blocks the manuscript going out.  A check that is
structurally inapplicable in some runs is a PRE-FLIGHT, not a gate; those are listed at
the bottom and are run separately, so that a reader never learns to skim past a green
line that could not have been red.

Exit 0 iff every gate passes.
"""
import os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = os.path.join(ROOT, ".venv", "bin", "python")
PAPER = os.path.join(ROOT, "papers", "paper_A_contextuality_gaps.md")
PDFS = {
    "authors": os.path.join(ROOT, "papers",
                            "Oktiabrev_theta_alpha_gaps_n11_FOR-AUTHORS_draft.pdf"),
    "journal": os.path.join(ROOT, "papers",
                            "Oktiabrev_theta_alpha_gaps_n11_FOR-EJC_submission.pdf"),
}


def sh(*cmd):
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr)


# ------------------------------------------------------------------ the gates

def g1_seals():
    """every preregistration is byte-identical to its seal, and each sealing commit
    precedes that stage's results -- catches a sealed file edited after the fact"""
    rc, out = sh("bash", os.path.join(ROOT, "scripts", "verify_seals.sh"))
    tail = [l for l in out.strip().split("\n") if l.strip()][-1:]
    return rc == 0, (tail[0] if tail else "")


def g2_claims():
    """every number printed in either paper matches the repository -- catches a figure
    that no artefact produces, and a source attribution that drifted"""
    rc, out = sh(PY, os.path.join(ROOT, "scripts", "verify_paper_claims.py"))
    m = re.search(r"(\d+) comparisons, (\d+) mismatches", out)
    return rc == 0, (m.group(0) if m else out.strip().split("\n")[-1])


def g3_emphasis():
    """no '**' pair straddles a block boundary -- catches bold opened in a blockquote and
    closed in the paragraph after it, which prints literal asterisks while a
    document-wide parity count stays even and sees nothing"""
    sys.path.insert(0, os.path.join(ROOT, "scripts"))
    import build_paper_pdf as B
    raw = open(PAPER, encoding="utf-8").read()
    body = raw[re.match(r"^---\n(.*?)\n---\n", raw, re.S).end():]
    try:
        B.check_emphasis(body)
    except SystemExit as e:
        return False, str(e)
    return True, "no '**' pair straddles a block boundary"


def g4_src_stripped():
    """no internal [src: ...] annotation survives typesetting -- catches our own
    verification apparatus leaving the machine inside a draft"""
    sys.path.insert(0, os.path.join(ROOT, "scripts"))
    import build_paper_pdf as B
    raw = open(PAPER, encoding="utf-8").read()
    body = raw[re.match(r"^---\n(.*?)\n---\n", raw, re.S).end():]
    n = body.count("[src:")
    for ed in ("authors", "journal"):
        if "[src:" in B.strip_src(B.apply_edition(body, ed)):
            return False, "an annotation survived stripping in the %s edition" % ed
    return True, "%d in the source, 0 in either edition" % n


def g5_pdf_current():
    """the shipped PDFs are the current source -- catches a PDF that went out one edit
    behind the text it is supposed to typeset"""
    sys.path.insert(0, os.path.join(ROOT, "scripts"))
    from preflight_printed_identities import extract
    import tempfile
    tmp = tempfile.mkdtemp()
    for ed, shipped in PDFS.items():
        if not os.path.exists(shipped):
            return False, "%s edition has never been built" % ed
        out = os.path.join(tmp, ed + ".pdf")
        rc, log = sh(PY, os.path.join(ROOT, "scripts", "build_paper_pdf.py"),
                     "--edition", ed, "--out", out)
        if rc != 0:
            return False, "%s edition does not build" % ed
        a = re.sub(r"\s+", " ", extract(shipped, "gs")[0]).strip()
        b = re.sub(r"\s+", " ", extract(out, "gs")[0]).strip()
        if a != b:
            return False, "%s edition: shipped PDF differs from a rebuild" % ed
    return True, "both editions identical to a rebuild from the source"


def g6_bibliography():
    """the reference list and the body cite the same works, checked in both directions --
    catches an entry added from memory and a work cited in one passing clause and lost"""
    rc, out = sh(PY, os.path.join(ROOT, "scripts", "check_bibliography.py"))
    m = re.search(r"(\d+) discrepancy", out)
    return rc == 0, ("%s discrepancies" % m.group(1) if m else out.strip().split("\n")[-1])


GATES = [
    ("G1  seals",              g1_seals),
    ("G2  paper claims",       g2_claims),
    ("G3  emphasis blocks",    g3_emphasis),
    ("G4  [src:] stripping",   g4_src_stripped),
    ("G5  PDF matches source", g5_pdf_current),
    ("G6  bibliography",       g6_bibliography),
]

PREFLIGHTS = [
    ("P1  printed fraction=decimal identities, both extractors",
     "scripts/preflight_printed_identities.py --extractor {gs|pdfminer}",
     "reads the built PDFs, and papers/ is gitignored: on a clean clone there is nothing "
     "for it to look at, ever, so it can never be red in a release run"),
    ("P2  edition comparison",
     "word-multiset diff of the two PDFs, both extractors",
     "the expected difference is the title block alone; run by hand because what counts "
     "as an allowed difference is a judgement, not a threshold"),
]


def main():
    listing = "--list" in sys.argv
    print("\n  MANUSCRIPT GATES — %d, by name\n" % len(GATES))
    for name, fn in GATES:
        doc = " ".join((fn.__doc__ or "").split())
        print("    %-24s %s" % (name, doc))
    print("\n  PRE-FLIGHTS — %d, NOT gates:\n" % len(PREFLIGHTS))
    for name, how, why in PREFLIGHTS:
        print("    %-24s %s" % (name, how))
        print("    %-24s   not a gate: %s" % ("", why))
    if listing:
        return 0

    print("\n  " + "-" * 74 + "\n")
    bad = 0
    for name, fn in GATES:
        ok, detail = fn()
        bad += not ok
        print("    %-24s %-6s %s" % (name, "PASS" if ok else "FAIL", detail))
    print("\n  %d of %d gates passed.\n" % (len(GATES) - bad, len(GATES)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
