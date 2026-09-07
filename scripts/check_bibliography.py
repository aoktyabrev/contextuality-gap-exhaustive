#!/usr/bin/env python3
"""Two-way cross-check between the body of Paper A and its reference list.

    .venv/bin/python scripts/check_bibliography.py

The list under `## References` is a REGROUPING of works already cited in the body.  That
claim is only true if it holds in BOTH directions, so both are checked and both are
printed -- including when a direction is empty, which is the expected outcome.

  A. cited in the body, absent from the list
  B. in the list, cited nowhere in the body
  D. an identifier printed in the list -- DOI, arXiv id, URL, SHA-256 -- that does not
     occur verbatim in SOURCES.md or, for this repository's own record, in CITATION.cff
     or README.md.  This is rule 0 made mechanical: a bibliography is exactly the place
     where a volume number or a DOI gets typed from memory, and it is exactly the kind
     of error a reader cannot catch.

THE BUG THIS CATCHES, named so the check is not vacuous.  A reference list assembled by
reading a body drifts in two ways, and both happened while this one was being built.  It
GAINS an entry that "obviously belongs" but that the text never cites -- for a while that
was the customary journal citation for nauty, which this project had not downloaded, and
adding it would have put a memory-sourced entry into a list whose whole point is that none
of it comes from memory.  It was added only on 2026-09-07, and only after the dump and
SOURCES.md S19 existed.  And it LOSES a work cited in one passing clause: the authors'
Zenodo archive is named only in section 8, and a list built from the introduction misses it.

NOTE ON WHAT DIRECTION B DOES NOT DO.  B iterates over WORKS, so it catches a DECLARED work
whose body anchor has vanished; it cannot see an entry invented in the list, because an
invented entry is not in WORKS.  Those are caught by the entry count, and -- when they carry
an identifier -- by direction D.  Both were verified against deliberately broken copies.

WHY THE ANCHORS ARE HAND-WRITTEN.  Deriving the body-side inventory from the list would
make the check pass by construction.  WORKS below is transcribed by hand from reading the
body, the way `papers/claims.json` is; each row carries a body anchor and a list anchor
and the two are compared, never generated from one another.

Every search is whitespace-flattened first.  The source is hard-wrapped, so a plain
multi-word search over it returns FALSE ZEROS -- a mistake that has already cost this
project a missed claim more than once.

Exit 0 when both directions are empty and every entry is accounted for, 1 otherwise,
2 if there is no reference list at all.
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "papers", "paper_A_contextuality_gaps.md")

# name                       | must occur in the BODY               | must occur in the LIST
WORKS = [
    ("Lovász 1979",            "On the Shannon capacity of a graph",  "IEEE Trans. Inform. Theory"),
    ("Cabello-Severini-Winter","Graph-theoretic approach to quantum", "10.1103/PhysRevLett.112.040401"),
    ("Amselem et al. 2012",    "Experimental fully contextual",       "10.1103/PhysRevLett.108.200405"),
    ("quantum-graphs database","codetables.de/larsed/quantum_graphs", "Database of Quantum Graphs"),
    ("arXiv:2605.12828",       "arXiv:2605.12828",                    "Maximum Contextuality Gap on Eight"),
    ("authors' Zenodo archive","authors' Zenodo archive",             "10.5281/zenodo.20465134"),
    ("McKay, graph data",      "graph{n}c.g6",                        "Combinatorial data"),
    ("McKay-Piperno, nauty",   "nauty 2.9.3",                         "Practical graph isomorphism, II"),
    ("Knuth, Sandwich Theorem","Knuth's Sandwich Theorem",            "Electron. J. Combin."),
    ("Nie-Ranestad-Sturmfels", "Ranestad and Sturmfels",              "algebraic degree of semidefinite"),
    ("OEIS A001349",           "OEIS A001349",                        "oeis.org/A001349"),
    ("this repository",        "10.5281/zenodo.22031808",             "A. Oktiabrev,"),
]


def flat(s):
    return re.sub(r"\s+", " ", s)


def main():
    raw = open(SRC, encoding="utf-8").read()
    m = re.search(r"^## References\s*$", raw, re.M)
    if not m:
        print("  NO REFERENCE LIST in", os.path.relpath(SRC, ROOT))
        return 2
    body = flat(raw[:m.start()])
    refs = flat(raw[m.start():].split("## Appendix")[0])

    n_entries = len(re.findall(r"(?m)^\s*(\d+)\.\s", raw[m.start():].split("## Appendix")[0]))
    print("  %d entries in the list, %d works transcribed by hand from the body\n"
          % (n_entries, len(WORKS)))

    a = [(n, la) for n, ba, la in WORKS if ba in body and la not in refs]
    b = [(n, ba) for n, ba, la in WORKS if la in refs and ba not in body]
    lost = [(n, ba) for n, ba, la in WORKS if ba not in body and la not in refs]

    print("  A. cited in the body, ABSENT from the list:")
    for n, la in a:
        print("       %-26s list anchor %r not found" % (n, la))
    if not a:
        print("       (empty)")

    print("\n  B. in the list, CITED NOWHERE in the body:")
    for n, ba in b:
        print("       %-26s body anchor %r not found" % (n, ba))
    if not b:
        print("       (empty)")

    if lost:
        print("\n  C. transcribed work found on NEITHER side (a stale anchor, or a work"
              "\n     dropped from the paper):")
        for n, ba in lost:
            print("       %-26s %r" % (n, ba))

    # D. every identifier printed in the list must come from a recorded dump
    backing = ""
    for f in ("SOURCES.md", "CITATION.cff", "README.md"):
        backing += flat(open(os.path.join(ROOT, f), encoding="utf-8", errors="replace").read())
    ids = set()
    # non-greedy quantifiers here are a silent way to make this check vacuous: an
    # earlier draft matched "https://co" and then confirmed that two characters occur
    # in SOURCES.md.  Every pattern below is anchored to consume the whole identifier.
    for rx in (r"10\.\d{4,9}/[-._;()/:A-Za-z0-9]+[A-Za-z0-9]",
               r"arXiv:(?:[a-z-]+/\d{7}|\d{4}\.\d{4,5})",
               r"https?://[^\s`]+",
               r"\b[0-9a-f]{64}\b"):
        ids |= {i.rstrip(".,;:") for i in re.findall(rx, refs)}
    unbacked = sorted(i for i in ids if i not in backing)
    print("\n  D. identifiers printed in the list with NO recorded dump behind them:")
    for i in unbacked:
        print("       %s" % i)
    if not unbacked:
        print("       (empty)   — %d identifiers checked" % len(ids))

    bad = len(a) + len(b) + len(lost) + len(unbacked)
    if n_entries != len(WORKS):
        print("\n  ENTRY COUNT MISMATCH: the list prints %d entries, %d works are declared"
              % (n_entries, len(WORKS)))
        bad += 1
    print("\n  %d discrepancy(ies)." % bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
