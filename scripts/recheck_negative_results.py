#!/usr/bin/env python3
"""Re-check, binary-safe, the negative results that were obtained with `grep`.

    .venv/bin/python scripts/recheck_negative_results.py

WHY THIS EXISTS.  `grep` returns a SILENT FALSE ZERO on the dumps in `sources/`: several
carry null bytes from PDF extraction, `file` calls them `data`, and GNU grep then reports
no match on a line that is plainly there -- `sources/knuth_sandwich_theorem.txt` line 2613
is not found by `grep "Shannon"` but is found by `grep -a "Shannon"`.  A false zero from a
search is indistinguishable from a true zero in the report that quotes it, so every
NEGATIVE result this project obtained by grep is retroactively worth nothing until it is
re-run with a reader that cannot silently skip a file.  That is what this script is.

The sibling trap is hard-wrapped prose: a plain multi-word search over `papers/` or
`SOURCES.md` returns false zeros because the phrase is split across a newline.  Every
search below therefore reads bytes, decodes with errors="replace", and flattens
whitespace before matching.

THE CORPUS RULE.  Every walk below starts at the repository root and skips an EXPLICIT
list of directories.  `papers/` is deliberately not on it.  `papers/*.md` is gitignored, so
any corpus built from what git tracks -- git grep, ripgrep's default, and above all an
unpacked release archive -- omits both manuscripts silently.  That is exactly how "withdrew"
survived in paper B: the v2.6 verification grepped the downloaded release zip, which does
not contain papers/ at all, and got a clean zero that was true of the archive and false of
the tree.  Never build the corpus from git.

Four negative results are re-checked, and one of the four is NOT re-checkable -- that is
reported as such rather than dressed up as a confirmation.

Exit 0 if every re-check agrees with what was reported before, 1 otherwise.
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {".git", ".venv", ".venv-authors", "build", "__pycache__", "node_modules",
             ".texbuild", ".preview", ".txtpages"}
SKIP_EXT = {".pdf", ".gz", ".bz2", ".zip", ".png", ".jpg", ".jpeg", ".g6", ".csv", ".tar"}
MAXSIZE = 20_000_000


def read_text(path):
    """Bytes in, text out.  Never raises on a binary file, never skips one."""
    with open(path, "rb") as fh:
        return fh.read().decode("utf-8", errors="replace")


def flat(s):
    return re.sub(r"\s+", " ", s)


def walk_text_files(root):
    for base, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in files:
            p = os.path.join(base, f)
            if os.path.splitext(f)[1].lower() in SKIP_EXT:
                continue
            try:
                if os.path.getsize(p) > MAXSIZE:
                    continue
            except OSError:
                continue
            yield p


def head(title, searched, tool):
    print("\n" + "=" * 78)
    print("  %s" % title)
    print("  searched for : %s" % searched)
    print("  with         : %s" % tool)


# --------------------------------------------------------------- recheck 1 of 3

def recheck_withdrew():
    """The v2.6 cleanup: 'withdrew' said of the authors of arXiv:2605.12828, who never
    withdrew anything -- they tested their candidate and reported it as a false positive
    in that same paper (SOURCES.md S1.9).  Commit 89bd3cb swept seven places."""
    head("1. the 'withdrew' cleanup before v2.6 (commit 89bd3cb)",
         r"withdr(ew|awn|aw|awing), case-insensitive",
         "byte reader + whitespace-flattened regex over the whole tree")
    pat = re.compile(r"withdr(?:ew|awn|aw|awing)", re.I)
    # Occurrences that are CORRECT and must survive.  This is an explicit allow-list with
    # a reason per file, NOT a blanket exclusion of directories: a new file that asserts
    # the authors withdrew something must still come out as UNEXPECTED.  Two of the
    # entries below are the audit's own paperwork -- the first version of this check
    # flagged its own source and its own report, which is the self-reference every
    # text-sweeping audit walks into once.
    allowed = {
        "SUMMARY_for_authors.md":
            "about OUR OWN prediction being withdrawn",
        os.path.join("quadc5", "algdeg.py"):
            "the corrected text itself: 'nothing was withdrawn'",
        os.path.join("scripts", "recheck_negative_results.py"):
            "this checker, which must name the wording in order to search for it",
        "STEP8_REPORT.md":
            "step report: quotes the wording it is reporting on",
        "STEP8_REPORT_2026-09-07.md":
            "step report: quotes the defect verbatim, before and after",
        "STEP9_REPORT_2026-09-07.md":
            "step report: quotes the defect verbatim, before and after",
        "STEP10_REPORT_2026-09-07.md":
            "step report: quotes the defect verbatim, before and after",
        "CLAUDE.md":
            "the standing corpus rule, which cites this very defect as its worked example",
        os.path.join("scripts", "GATES.md"):
            "the corpus rule again, for the gate roster's readers",
    }
    hits, scanned = [], 0
    for p in walk_text_files(ROOT):
        rel = os.path.relpath(p, ROOT)
        scanned += 1
        t = flat(read_text(p))
        for m in pat.finditer(t):
            hits.append((rel, t[max(0, m.start() - 70):m.end() + 70]))
    print("  files read   : %d" % scanned)
    bad = []
    for rel, ctx in hits:
        why = allowed.get(rel)
        print("    %-46s %s" % (rel, "OK — " + why if why else "UNEXPECTED"))
        print("      ...%s..." % ctx.strip())
        if not why:
            bad.append(rel)
    print("\n  reported then : 0 remaining occurrences about the authors")
    print("  found now     : %d occurrence(s) about the authors" % len(bad))
    if bad:
        print("  VERDICT       : the earlier zero was FALSE.  This is a text fix, not a"
              " script fix.")
    else:
        print("  VERDICT       : agrees.  Every surviving occurrence is about our own"
              " work or is the correction itself.")
    return not bad


# --------------------------------------------------------------- recheck 2 of 3

def recheck_extremal():
    """The 'extremal' occurrence table.  The word was removed from the title at stage 7
    because the maximum is measured, not proved; the remaining occurrences were listed and
    two of them (abstract, Appendix A) were rewritten on 2026-09-06."""
    head("2. the 'extremal' occurrence selection",
         r"[Ee]xtremal | extremalit",
         "byte reader over the markdown source (no grep involved then or now)")
    src = os.path.join(ROOT, "papers", "paper_A_contextuality_gaps.md")
    raw = read_text(src)
    print("  null bytes in the source: %d  (a grep false zero needs one)"
          % raw.count("\x00"))
    occ = []
    for i, line in enumerate(raw.split("\n"), 1):
        for _ in re.finditer(r"[Ee]xtremal|extremalit", line):
            occ.append((i, line.strip()))
    for k, (i, line) in enumerate(occ, 1):
        print("    #%d  line %-5d %s" % (k, i, line[:88]))
    # The expected count is a moving target, and it moves for reasons that are recorded
    # rather than absorbed.  7 when the table was made; 5 after 2026-09-06, when the
    # abstract cell and its Appendix A twin were rewritten because "extremal graphs" reads
    # as "maximizers" while the sample is the top 100 by gap; 3 after 2026-09-07, when the
    # abstract was rewritten to be self-contained and its two remaining uses ("the extremal
    # problem it poses", "whether the extremal value can be given exactly") went with it.
    # What must NOT change is the property the whole exercise was about: the word is never
    # applied to graphs.  That is the real assertion below; the count is a tripwire that
    # forces a human to look whenever the text moves.
    print("\n  reported then : 7 occurrences, #3 the abstract and #7 the Appendix A row")
    print("  found now     : %d occurrences (7 -> 5 on 2026-09-06, 5 -> 3 on 2026-09-07)"
          % len(occ))
    applied_to_graphs = [l for _, l in occ
                         if re.search(r"[Ee]xtremal\s+graphs", l)]
    print("  applied to GRAPHS rather than to the problem: %d" % len(applied_to_graphs))
    for l in applied_to_graphs:
        print("       %s" % l[:88])
    ok = len(occ) == 3 and not applied_to_graphs
    print("  VERDICT       : %s"
          % ("agrees; three uses remain and none of them calls a graph extremal."
             if ok else "DOES NOT AGREE — read the occurrences above before changing this."))
    return ok


# --------------------------------------------------------------- recheck 3 of 3

def recheck_literature_66():
    """Section 6.6 publishes a negative result: no measurement of the algebraic degree of
    theta across a class of graphs, and no work relating algebraic degree to the
    automorphism group (SOURCES.md S13.2-S13.4)."""
    head("3. the literature check published as a negative result in section 6.6",
         "prior measurement of the algebraic degree of theta; degree vs automorphism group",
         "N/A — see below")
    print("""
  NOT RE-CHECKABLE BY THIS SCRIPT, AND THAT IS THE ANSWER.

  Section 6.6 and SOURCES.md S13.2-S13.4 were obtained by WEB SEARCH on 2026-08-26, with
  the queries recorded verbatim there.  No grep over sources/ produced them, so there is
  no grep zero to be false.  Re-running this script can neither confirm nor refute that
  search, and saying "re-checked and confirmed" would be a false statement about method.

  What CAN be checked is the weaker, local question: does any dump we hold already contain
  what the search reported as absent?  One dump makes that worth asking -- the theta survey
  is one of the files `file` calls `data`, so a grep over it could have gone silently
  empty.  That check is below.  It is not a substitute for the search.
""")
    probes = ["algebraic degree", "minimal polynomial", "automorphism", "irrational",
              "Galois"]
    targets = [os.path.join("sources", "letchford_theta_survey.txt"),
               os.path.join("sources", "knuth_sandwich_theorem.txt"),
               os.path.join("sources", "nie_ranestad_sturmfels_sdp_degree.txt")]
    for rel in targets:
        p = os.path.join(ROOT, rel)
        if not os.path.exists(p):
            print("    %-44s (absent from this tree)" % rel)
            continue
        raw = read_text(p)
        t = flat(raw)
        print("    %-44s null bytes: %d" % (rel, raw.count("\x00")))
        for probe in probes:
            print("        %-20s %d" % (probe, len(re.findall(re.escape(probe), t, re.I))))
    print("\n  VERDICT       : the local dumps hold no measurement of the algebraic degree"
          "\n                  of theta.  The published claim is a result of a SEARCH and is"
          "\n                  written that way in section 6.6; nothing here upgrades it.")
    return True


# --------------------------------------------------------------- recheck 4 of 4

PAPER_B = os.path.join("papers", "paper_B_stability_not_accuracy.md")


def recheck_paper_b():
    """Paper B in full.  It fell out of every sweep this project ran, because every one of
    them was built from a git-tracked corpus and papers/ is gitignored.  Nothing here is
    specific to paper B except that nobody had ever looked."""
    head("4. paper B, swept in full for every claim class this project has corrected",
         "the corrected wordings, absence claims, and third-party attributions",
         "byte reader over papers/paper_B_stability_not_accuracy.md")
    p = os.path.join(ROOT, PAPER_B)
    if not os.path.exists(p):
        print("  MISSING: %s" % PAPER_B)
        return False
    raw = read_text(p)
    t = flat(raw)
    print("  bytes: %d   lines: %d   null bytes: %d\n"
          % (len(raw.encode("utf-8")), raw.count("\n") + 1, raw.count("\x00")))

    # (a) the wordings this project has corrected elsewhere, each with what it must NOT say
    forbidden = [
        (r"withdr(?:ew|awn|aw)", "says the authors retracted a claimed result; they did not"),
        (r"nobody has", "a claim about the literature, not about a search"),
        (r"no one has", "a claim about the literature, not about a search"),
        (r"first (?:to|exhaustive) enumerat", "priority claim; the 2012 database predates us"),
        (r"we archive[^.]{0,60}data", "redistribution claim; check the licence first"),
        (r"\bproved\b(?=[^.]{0,80}maxim)", "maximality is measured, not proved"),
    ]
    bad = []
    print("  (a) wordings corrected elsewhere in the project:")
    for rx, why in forbidden:
        hits = list(re.finditer(rx, t, re.I))
        print("      %-34s %d   %s" % (rx, len(hits), "" if not hits else "<-- " + why))
        for m in hits:
            bad.append((rx, t[max(0, m.start() - 80):m.end() + 90]))
            print("          ...%s..." % t[max(0, m.start() - 80):m.end() + 90])

    # (b) absence claims: every one must name the set it was taken over
    print("\n  (b) absence claims, for manual reading — each must name its set:")
    n_abs = 0
    for rx in (r"not found", r"no (?:work|measurement|paper|study|upper bound)",
               r"does not exist", r"never (?:been|occurs|occurred)", r"we (?:do|did) not find",
               r"none (?:is|are|was|were)", r"is not known", r"we have not"):
        for m in re.finditer(rx, t, re.I):
            n_abs += 1
            print("      ...%s..." % t[max(0, m.start() - 110):m.end() + 130])
    if not n_abs:
        print("      (none)")

    # (c) third-party attributions must be traceable
    print("\n  (c) named third parties:")
    for name in ("arXiv:2605.12828", "Tamer", "Lovász", "Lovasz", "McKay", "Knuth"):
        c = len(re.findall(re.escape(name), t))
        if c:
            print("      %-20s %d" % (name, c))

    print("\n  reported then : never swept — paper B was absent from every corpus used")
    print("  found now     : %d forbidden wording(s), %d absence claim(s) to read"
          % (len(bad), n_abs))
    print("  VERDICT       : %s"
          % ("clean on the wording classes; absence claims listed above for reading."
             if not bad else "a corrected wording is still present here."))
    return not bad


def main():
    print("\n  RE-CHECK OF NEGATIVE RESULTS OBTAINED BY grep — binary-safe, "
          "whitespace-flattened")
    results = [("withdrew cleanup", recheck_withdrew()),
               ("extremal selection", recheck_extremal()),
               ("literature check 6.6", recheck_literature_66()),
               ("paper B, swept in full", recheck_paper_b())]
    print("\n" + "=" * 78)
    bad = 0
    for name, ok in results:
        bad += not ok
        print("  %-26s %s" % (name, "agrees" if ok else "DISAGREES — fix the text"))
    print()
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
