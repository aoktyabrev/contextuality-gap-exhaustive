# Manuscript gates

The roster lives in `scripts/run_gates.py` and is printed by name on every run:

```bash
.venv/bin/python scripts/run_gates.py --list    # roster only
.venv/bin/python scripts/run_gates.py           # roster, then run it
```

This file exists because **"all gates green" was reported three times against three
different sets of checks**, because the set lived in whoever was running it rather than
in the repository. A report that says the gates passed without naming them is not
accepted. The runner is the authority; this file is the explanation.

## What counts as a gate

Something that (a) can fail on the current tree, (b) names the concrete bug it must
catch, and (c) blocks the manuscript going out. A test that cannot fail is vacuous —
`PREREGISTRATION.md` §3.1 — so each gate below carries the bug it exists for, and **every
gate on this roster now has a negative test**: the check was run against a deliberately
broken tree and confirmed to go red, and the tree was restored byte-identically afterwards.

A gate that has never been red is a pre-flight in the worst sense. G2, G4 and G6 were
exercised when they were written; **G1, G3 and G5 were not, and were exercised on
2026-09-07** — the table below records what was broken and what came back.

A check that is structurally inapplicable in some runs is a **pre-flight**, not a gate.
Calling one a gate teaches a reader to skim past a green line that could never have been
red.

## The gates

| | gate | catches |
|---|---|---|
| G1 | seals | a sealed preregistration edited after the fact, or a sealing commit that does not precede its stage's data |
| G2 | paper claims | a printed number that no artefact produces, and a source attribution that drifted |
| G3 | emphasis across blocks | bold opened in a blockquote and closed in the next paragraph — prints literal asterisks, and a document-wide parity count stays even and sees nothing [^g3] |
| G4 | `[src:]` stripping | our own verification apparatus leaving the machine inside a draft |
| G5 | PDF matches source | a PDF that went out one edit behind the text it typesets |
| G6 | bibliography | an entry added from memory, a work cited in one passing clause and lost, and an identifier typed rather than copied from a dump [^g6] |

[^g3]: This one is not hypothetical: it happened in §1.2 and reached both PDFs.

[^g6]: Three directions, all printed even when empty — cited-but-unlisted,
listed-but-uncited, and every DOI / arXiv id / URL / SHA-256 in the list checked to occur
verbatim in `SOURCES.md`, `CITATION.cff` or `README.md`. The negative tests: an entry
removed from the list, an entry invented that nothing cites, and one digit changed in a
DOI. All three go red.

## The pre-flights

| | pre-flight | why it is not a gate |
|---|---|---|
| P1 | printed `fraction = decimal` identities, both extractors | it reads the built PDFs, and `papers/` is gitignored — on a clean clone there is nothing for it to look at, ever |
| P2 | edition comparison, both extractors | the expected difference is the title block alone; what counts as an allowed difference is a judgement, not a threshold, so it is read rather than asserted |

Both are run by hand immediately before a draft is sent:

```bash
for E in gs pdfminer; do
  .venv/bin/python scripts/preflight_printed_identities.py --extractor $E papers/*.pdf
done
```

**Two extractors, not one.** `pdftotext` is absent on this machine, so the two are
ghostscript's `txtwrite` and `pdfminer.six`. They disagree in whitespace — ghostscript
drops interword spaces on justified lines — so every consumer flattens whitespace first,
and a difference that appears under one extractor and not the other is an extraction
artefact rather than a fact about the document. That distinction has already been load
bearing twice.

**And here is what two extractors do NOT buy you.** They cross-check each other, so they
catch anything one of them does and the other does not. They are blind by construction to
anything *both* do — and a shared encoding quirk is exactly that. On 2026-09-07 a comparison
of the typeset abstract against its HTML version reported that Δ had vanished from the
paper, **and both extractors agreed**, which by the paragraph above reads as evidence that
the difference is real. It was not. xelatex sets `\Delta` with a glyph both extractors read
back as **U+2206 INCREMENT (∆)**, not U+0394 GREEK CAPITAL DELTA (Δ); the comparison's
character class covered the Greek block and not U+2206, so the token silently dropped out.
The character was in the document 49 times, in both extractions.

So agreement between the two is **not** a guarantee that a difference is real; it only rules
out one extractor misbehaving alone. What settled it was neither extractor: reading the
generated `.tex` (`\ensuremath{\Delta}` was plainly there) and **counting occurrences
instead of trusting a zero**. Both are the same habit the `sources/` trap teaches — go to the
material, and never accept a zero you have not tried to falsify.

## The negative tests, by gate

Each row is a mutation applied to the real tree, the gate run against it, and the tree then
restored. The restoration is verified, not assumed.

| gate | what was broken | result |
|---|---|---|
| G1 | a line appended to `PREREGISTRATION_STAGE9.md` after its seal | red [^n1] |
| G1 | one line changed *inside* the 788-line sealed prefix of `SOURCES.md` | red [^n2] |
| G2 | exercised when written: a printed number no artefact produces | red |
| G3 | `**` opened in a blockquote, closed in the paragraph after it | red [^n3] |
| G4 | exercised when written: a `[src:]` annotation surviving stripping | red |
| G5 | a section heading edited in the source, PDFs left as shipped | red [^n4] |
| G6 | an entry removed from the list | red — direction A + entry count |
| G6 | an entry invented that nothing cites | red — entry count + direction D [^n5] |
| G6 | one digit changed in a DOI | red — directions A and D |

[^n1]: `FAIL PREREGISTRATION_STAGE9.md differs from the sealed hash`, exit 1.

[^n2]: `FAIL SOURCES.md prefix does not match`, on all four stages whose seal covers 788
lines. This is the half of G1 that matters most in daily work: **appending** to
`SOURCES.md` is legal and stays green, editing the prefix does not.

[^n3]: `UNBALANCED ** across a block boundary, lines 307-307`. The injected text contains
two `**`, so it is *even* — a document-wide parity count stays green and sees nothing.
That is the whole point of the gate, and the negative test is what shows it.

[^n4]: `authors edition: shipped PDF differs from a rebuild`. Restoring the source turned
it green again with no rebuild, which confirms the comparison is against the source and
not against a timestamp.

[^n5]: **Not direction B, and an earlier report said it was.** B iterates over the
hand-declared `WORKS`, so it cannot see an entry that exists only in the list. An invented
entry is caught by the entry count, and additionally by D when it carries an identifier.
The coverage is real; the mechanism named for it was wrong.

## Re-checking negative results

`scripts/recheck_negative_results.py` re-runs, binary-safe, the negative results this
project obtained with `grep`. A false zero is indistinguishable from a true zero in the
report that quotes it, so those results are worth nothing until re-run with a reader that
cannot silently skip a file. It reports one of its three as **not re-checkable** — §6.6
came from web queries, not from grep — rather than dressing that up as a confirmation.

It is an audit, not a gate: it answers a question about the past, and a green run of it
does not block anything.

## The corpus rule — standing

**Any sweep over the tree includes `papers/` explicitly, despite `.gitignore`.**

`papers/*.md` and `papers/*.pdf` are gitignored. Every corpus built from what git tracks
therefore omits both manuscripts silently: `git grep`, `git ls-files`, a `ripgrep` default
run, and — the one that actually bit — **an unpacked release archive**.

Commit `89bd3cb` swept seven places for "withdrew" and the verification then ran
`grep -rl "withdrew" .` inside the downloaded v2.6 zip. The grep carried no exclusion flag
and was not at fault; the corpus was. `papers/paper_B_stability_not_accuracy.md` was not in
the archive at all, so the zero was a true answer to a weaker question, and the wording
survived in a manuscript meant for submission until 2026-09-07.

| corpus | answers | never answers |
|---|---|---|
| unpacked release archive | "did we ship it?" | "does the claim still stand anywhere?" |
| `git grep` / `git ls-files` | "is it in a tracked file?" | the same |
| `os.walk` from the repo root | "does it stand anywhere?" | — this is the one to use |

The same failure with a different corpus is searching `SOURCES.md` instead of `sources/`:
the customary nauty citation was declared unavailable on the strength of the index while
`sources/probe_nauty.html` had carried it since 2026-08-19. **The index is a pointer to the
evidence, not the evidence.**

### Where exclusions actually live in this repository

Audited 2026-09-07. **No script in this repository excludes files by `.gitignore`.** The
only tree-walking consumer is `scripts/recheck_negative_results.py`, which walks with
`os.walk` from the repo root and skips an explicit list — `.git`, `.venv`, `.venv-authors`,
`build`, `__pycache__`, `node_modules`, `.texbuild`, `.preview`, `.txtpages` — that does
**not** contain `papers`, so the manuscripts are covered and that is deliberate.

Every other mention of `.gitignore` in `scripts/` is a comment explaining why a check is a
pre-flight rather than a gate, and none of them is an exclusion:

| file | mention | still correct? |
|---|---|---|
| `run_gates.py:127` | P1 reads built PDFs; `papers/` is gitignored | yes — it is about a clean clone |
| `GATES.md` P1 row | the same | yes |
| `verify_paper_claims.py:178` | a property of the typeset PDF, `papers/` gitignored | yes |
| `preflight_printed_identities.py:7` | drafts are sent to named people, not published | yes |
| `run_n8_three_way.py:41` | `authors_run/` is a scratch copy and is gitignored | yes |

## A trap that belongs here

`grep` returns a **silent false zero** on the dumps in `sources/`: several carry null
bytes from PDF extraction, `file` calls them `data`, and a plain `grep` then reports no
match on a line that is plainly there — `knuth_sandwich_theorem.txt` line 2613 is not
found by `grep "Shannon"`. Always `grep -a` over `sources/`. The sibling trap for
hard-wrapped prose is in `CLAUDE.md`: flatten whitespace before matching.
