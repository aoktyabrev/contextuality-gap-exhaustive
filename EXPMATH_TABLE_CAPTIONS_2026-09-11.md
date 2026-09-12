# Подписи к двадцати таблицам — предложение, в рукопись не вставлено. 2026-09-11

**Требование.** `sources/uexm20_instructions_2026-09-09.txt`, строка 51 — «table(s) with
**caption(s)** (on individual pages)»; строка 113 — «Tables should present new information
rather than duplicating what is in the text. Readers should be able to **interpret the table
without reference to the text**».

**Правило, по которому они написаны.** Подпись говорит, что лежит в таблице: какие объекты,
какие столбцы, в каких единицах, при каком n, каким способом посчитано. Она не утверждает
ничего нового — ни вывода, ни оценки значимости, ни слова, которого нет в тексте как
установленного факта.

**Как это проверялось.** Каждая подпись собрана из того, что уже сказано во вводящем абзаце
или в самой таблице; ниже вводящий абзац приведён рядом, чтобы сверка шла в один проход.
Там, где формулировка взята из текста дословно, это видно по совпадению слов. Ни одна
подпись не начинается со слова, несущего интерпретацию: все двадцать начинаются с
существительного, называющего содержимое.

**Размещение.** Строкой выше таблицы, абзацем вида `**Table N.** …`. Это отличается от
единственного существующего случая — у таблицы 10 пояснение стоит **под** ней; предложение
по ней отдельное, см. её пункт.

**Вставлено 2026-09-11** после одобрения, с тремя поправками по замечаниям:
подпись 20 без числа строк; подпись 10 — только описательная строка над таблицей, существующий
абзац под ней не тронут; таблица 3 показана целиком перед вставкой. Дифф —
`EXPMATH_CAPTIONS_2026-09-11.diff`.

---

## 1 — §1.2.1, строки 134–141

*Вводит:* заголовок `#### 1.2.1 The per-graph comparison`; сразу под таблицей —
`**[measured]**` и ссылка на `runners/run_db_compare.py`. Следующий абзац: «At five sizes the
two sets are **identical, graph for graph**, and the graph6 labeling agrees as a string — no
isomorphism testing was needed anywhere.»

> **Table 1.** Per-graph comparison of the 2012 database with this work's sweep, n = 5…10.
> Columns: the number of graphs with ϑ > α in the database; the number in our sweep at
> threshold τ = 10⁻⁶; graphs listed only by the database; graphs listed only by us;
> disagreements in α over the graphs common to both; and the largest absolute difference in
> ϑ over those graphs. The two sets are compared as graph6 strings.

## 2 — §1.2.1, строки 163–172

*Вводит:* «Each now carries an **exact primal certificate**: a rational X, symmetric, unit
trace, zero on every edge, positive semidefinite by two independent methods, with 1ᵀX1 > α,
hence ϑ > α in exact rational arithmetic **[proved]**».

> **Table 2.** The eight ten-vertex graphs that our sweep reports with ϑ > α and the 2012
> database does not list. Columns: the graph6 code; the independence number α; the lower
> bound on 1ᵀX1 carried by that graph's exact primal certificate; and the lower bound on
> ϑ − α that follows from it. Both bounds are exact rationals, printed here in decimal.

## 3 — §1.2.2, строки 194–198

*Вводит:* «Their file is the natural third side because its set is **threshold-free**: it
returns the same 498 graphs at 10⁻⁵, 10⁻⁶ and 10⁻⁷, so what follows is a comparison of sets
and not of counts **[measured]**.»

> **Table 3.** Three-way comparison at n = 8 between the authors' 2026 enumeration, the 2012
> database, and this work. Rows: the number of graphs with ϑ > α; whether that set is
> identical to the other two as a set of graph6 strings; and the number of disagreements in
> α, with the population each was checked over. A dash marks a comparison that does not
> arise for that column.

## 4 — §2.3, строки 337–341

*Вводит:* «The filter's own cost, measured at n = 11 on 3000 graphs drawn from six `geng`
slices **[measured, on one machine; these are timings and they are machine-dependent]**».

> **Table 4.** Cost of the two filter steps at n = 11, measured on 3000 graphs drawn from six
> `geng` slices. Rows: the batched computation of α; the exact computation of χ(Ḡ); and their
> total. Times are microseconds per graph, on one machine.

## 5 — §2.3, строки 347–349

*Вводит:* «**The cost of what it replaces cannot be sampled, and this is the interesting
part.** The distribution of solver times at n = 11 is heavily tailed. From 40 000 rows drawn
at random across the whole eleven-vertex table **[measured]**». Под таблицей: «The
eleven-vertex run stored only the rows with Δ > 0, so the quantiles above are over the
**positive-gap** graphs that reached a solver — 1.008·10⁸ of them.»

> **Table 5.** Distribution of SDP solve time at n = 11, from 40 000 rows drawn at random
> across the eleven-vertex table. Columns: the median, the 90th and 99th percentiles, the
> largest single solve time recorded, and the share of total solver time spent on the slowest
> one per cent. Times in microseconds per graph. The eleven-vertex run stored only the rows
> with Δ > 0, so these quantiles are over the positive-gap graphs that reached a solver.

## 6 — §2.3, строки 375–379

*Вводит:* абзац о двух проверках, кончающийся «A 40 000-row sample of recorded times gives
15 048 µs — **9 % apart, and that agreement is the independent check**». Под таблицей: «**Two
things this table is not.** … no filterless run was ever made, so the 658 h is a projection
from a measured share and a measured mean, not a measurement.»

> **Table 6.** Sweep cost at n = 11 with and without the filter. Columns: mean time per graph,
> and the wall-clock time projected on seven cores. Rows: the run as it was made, with the
> filter; the same sweep without it; and the two ratios between them — SDP cost to filter
> cost per graph, and projected total to observed total. The filtered figures come from the
> run's own recorded total; the unfiltered line is a projection, as no such run was made.

## 7 — §2.3.1, строки 413–418

*Вводит:* «Measured at n = 9, where every row of the sweep was kept, on zero-gap graphs that
reached a solver … **The stall test is this:** refine at `dps` = 240 and again at 480, and
call the graph *converged* iff the residual at the higher precision is smaller than the lower
one's by a factor of at least 10¹⁰; anything else is a stall.»

> **Table 7.** Refinement stalls against solve time at n = 9, on the zero-gap graphs that
> reached a solver. Rows: four bands of the solve-time distribution. Columns: the band's
> median solve time in milliseconds; and the number of graphs, out of a 40-graph sample from
> that band, whose refinement stalled by the residual-scaling test stated in this section.

## 8 — §2.3.1, строки 427–430

*Вводит:* «Rank does correlate with solve time, ρ = +0.639 on 600 graphs **[measured]**. But
the two top bands are *both* 100 % rank ≥ 3, so rank cannot distinguish them, and holding the
rank fixed leaves the effect standing».

> **Table 8.** The same stall counts at n = 9 with the rank of the primal optimum held fixed.
> Rows: rank 4 and rank 5. Columns: stalls out of 22 graphs in the slow band and out of 22 in
> the upper band, each with that band's median solve time in milliseconds; and the p-value of
> Fisher's exact test between the two bands at that rank.

## 9 — §2.3.1, строки 440–445

*Вводит:* «The two sizes are not the same experiment and must not be presented as one: at
n = 9, 93.65 % of the graphs reaching a solver have Δ = 0, while at n = 11 only 0.063 % do
**[measured]** — the populations are inverted».

> **Table 9.** Refinement stalls against solve time at two sizes. Rows: four bands of the
> solve-time distribution. Columns: n = 9 on the zero-gap graphs, and n = 11 on the
> positive-gap graphs. Each cell gives the share of that band's sample which stalled, the
> size of the sample, and the band's median solve time in milliseconds.

## 10 — §3.1, строки 498–506 — **особый случай, у неё уже есть пояснение**

*Вводит:* заголовок `### 3.1 The table`. **Под** таблицей уже стоит абзац, начинающийся
«**Caption, written to stand on its own because tables get quoted without them.** Δ_max is
the gap of the graph the sweep returned as largest at that size; **its maximality is
measured, not proved** (§4.4). …» — и он ни одного столбца не описывает.

Предложение: существующий абзац **оставить дословно и на месте**, а над таблицей добавить
только описательную строку. Тогда ничего одобренного не переписывается, а требование строки
113 закрывается.

> **Table 10.** The series over n = 5…11. Columns: the size n; Δ_max as a decimal; its exact
> closed form where one exists; the degree of ℚ(ϑ) over ℚ; d\*; the graph6 code of the
> maximizer; and that graph's edge count, independence number, and automorphism group order.
> The paragraph below the table states what is proved and what is measured in each column.

## 11 — §3.3, строки 585–588

*Вводит:* «**What “proved” means here.** The verification is carried out in exact arithmetic
over ℚ(ϑ), with no floating point in the decisive layer».

> **Table 11.** The two exact checks that establish ϑ of the eight-vertex maximizer. Rows: the
> primal certificate and the dual certificate. Columns: the conditions verified, and the
> inequality each one yields. All arithmetic is over ℚ(ϑ).

## 12 — §3.3, строки 613–622

*Вводит:* «Taking the exact root above, truncating it to D significant digits, and running an
**ascending** integer-relation search (PSLQ, degrees 1, 2, 3, 4, coefficient bound 10⁶,
tolerance 10^−(D−3)), the first relation returned is **[measured]**».

> **Table 12.** Ascending integer-relation search on the exact eight-vertex root, truncated to
> D significant digits. Columns: D; the first relation PSLQ returns at that precision; and
> whether that relation is the true minimal polynomial or a spurious one. Search parameters:
> degrees 1 to 4, coefficient bound 10⁶, tolerance 10^−(D−3).

## 13 — §5.3, строки 784–787

*Вводит:* «T(13,5) is a maximum over m < 13, which includes **m = 12 — and twelve vertices
were never enumerated**. Our value is therefore a maximum over m ≤ 11, a proper subset. The
two transfer bounds involved have these feeding terms, all from the sweeps **[measured]**».

> **Table 13.** The terms feeding the two transfer bounds. Rows: T(12,5) as the maximum of
> D(m, m−6), and T(13,5) as the maximum of D(m, m−7). Columns: the feeding value at each m
> from 7 to 12, and the maximum over the row. A dash marks an m outside the range of that
> bound; m = 12 was never enumerated.

## 14 — §5.3, строки 823–826

*Вводит:* «What survives is narrower and is a fact about two sizes rather than a technique».

> **Table 14.** The upper layers at the two sizes where equality was checked by complete
> enumeration. Columns: the size n; the range of layers with a ≥ 5; the number of graphs in
> those layers; that number as a share of the sweep at that size; and the status of the
> check.

## 15 — §5.4, строки 841–844

*Вводит:* «The honest accounting of the replacement rule is this». Под таблицей: «The other
fifteen points agree with the 6 without testing it: they all have n − a ≤ 6, so the cap never
binds».

> **Table 15.** How many data points decide each constant in the replacement rule. Rows: the
> constant 5, and the constant 6. Column: the number of points at which that constant changes
> the verdict, as distinct from points that agree with it without testing it.

## 16 — §5.6, строки 869–872

*Вводит:* «A negative search result is worth exactly as much as the instrument that produced
it, so the instrument was measured on cases with known answers».

> **Table 16.** The directed search measured on cases whose answer is known in advance. Rows:
> two abilities of the search. Column: the number of control cases in which it succeeded, out
> of the number tried.

## 17 — §5.7, строки 888–890

*Вводит:* «The odd cycle C_{2a+1} sits in layer a at n = 2a+1, and its gap rises monotonically
to a limit of exactly ½ … while transfer bounds grow without that ceiling. The cycle beats the
transfer at a = 2, 3, 4 and loses from a = 5 on».

> **Table 17.** The odd cycle against the transfer bound in its own layer, a = 2…7. The row
> gives Δ(C_{2a+1}) − T(2a+1, a), so a positive entry is a cycle above the bound and a
> negative entry a cycle below it.

## 18 — §6.2, строки 970–973

*Вводит:* «The quantity everything below turns on is the fraction with no relation found, by
size and sample **[measured]**». Определение выборок — строки 946–947: «**A**, the top 100 by
Δ; **B**, a uniform random sample of the same size among graphs with Δ > 0; **C**, a Δ = 0
control».

> **Table 18.** Fraction of graphs for which no integer relation was found, by size and
> sample. Columns: n = 8…11. Rows: sample A, the top 100 by Δ at that size; and sample B, a
> uniform random sample of the same size among graphs with Δ > 0. Entries are fractions of
> the sample.

## 19 — §6.3, строки 996–1000

*Вводит:* «**All three sealed hypotheses failed their criteria [measured]:**».

> **Table 19.** The three hypotheses sealed before the Stage 9 measurement. Columns: the
> hypothesis; the criterion as it was sealed; the result measured against that criterion; and
> the verdict.

## 20 — Appendix A, строки 1298–1340

*Вводит:* заголовок `## Appendix A. What is proved, what is measured, what is observed`.

> **Table 20.** Every quantitative claim in this paper, with its tag and its location.
> Columns: the claim; its tag — proved, measured, observed, refuted, conditional, estimate,
> or not established — together with the qualification attached to it; and the section where
> the claim is made.

**Число строк из подписи убрано.** В предложении стояло «Forty-one rows». Оно было посчитано
руками при написании подписи, из репозитория не берётся и ни одним гейтом не покрыто: G2
сверяет с репозиторием только те числа, что перенесены в `papers/claims.json` вручную, — то
есть внесение туда воспроизвело бы ту же поломку. Живое число в подписи молча разошлось бы с
таблицей при первом же добавленном или снятом утверждении. Вернуть его можно только вместе с
отдельным гейтом, который считает строки приложения и сверяет с подписью.

---

## Три места, где я останавливался и выбирал более бедную формулировку

1. **Таблица 17.** «a positive entry is a cycle above the bound» — это арифметика вычитания,
   не вывод; но соблазн был написать «the cycle wins», а это уже оценка. Оставлено
   арифметическое прочтение, потому что без него таблица из одной строки не читается
   отдельно, как требует строка 113.
2. **Таблица 6.** В подписи сказано, что нефильтрованная строка — проекция, «as no such run
   was made». Это не новое утверждение: та же фраза стоит в абзаце под таблицей. Без неё
   подпись, читаемая отдельно, выдавала бы 658 ч за измерение.
3. **Таблица 10.** Соблазн был переписать существующий абзац в подпись целиком. Не стал:
   это одобренный текст, и в нём есть оценочная часть («its maximality is measured, not
   proved»), уместная в пояснении и неуместная как начало подписи.

## Чего в подписях нет намеренно

Ни в одной подписи нет: слов «significant», «striking», «as expected», «confirms»,
«demonstrates»; ни одной величины, которой нет в самой таблице или во вводящем абзаце; ни
одной ссылки на результат другой секции, кроме таблицы 10, где ссылка указывает на
существующий абзац под таблицей.
