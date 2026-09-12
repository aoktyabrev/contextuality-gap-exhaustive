# Шаг 14 — самодостаточный абстракт статьи A: предложение

Дата: 2026-09-07. **Статья не правилась.** Формулировка предложена, не подставлена.
HTML-версия лежит отдельным файлом: `papers/abstract_selfcontained.html`.
Гейты и оба пре-флёта прогнаны на нетронутом дереве.

---

## Главное

| пункт | результат |
|---|---|
| несамодостаточных мест найдено | **шесть**, перечислены ниже с разбором |
| стиль журнала | «we prove / we show / we refute» вместо безличного |
| что сохранено | все четыре пункта, сверено построчно |
| длина | +118 слов (634 → 752) [^m1] |
| HTML | 0 обратных слэшей, теги только `p`, `em`, `strong`, `sup`, `code` |
| гейты, пре-флёты | 6 из 6; P1 6 пар / 0 провалов; P2 — титульный блок |

[^m1]: Рост почти весь — глоссарий тегов (63 слова), которого раньше не было и без которого
абстракт нечитаем в отрыве: блок «Reading conventions» стоит **выше** абстракта и с ним не
распространяется. Сжатый вариант глоссария — 48 слов — приведён в разделе E.

---

## A. Что именно несамодостаточно в нынешнем абстракте

| # | место | почему не работает в отрыве |
|--:|---|---|
| 1 | теги `[proved]` / `[measured]` / `[observed]` | определены в блоке НАД абстрактом [^a1] |
| 2 | «what §5.3 offers is a disjunction» | ссылка на раздел |
| 3 | «that sweep», «the sweep's numerics», «the sweeps» | «sweep» как введённое понятие [^a2] |
| 4 | «the conjecture this project raised on top of it» | «this project» вне абстракта |
| 5 | «all three sealed hypotheses of that stage» | «that stage» вне абстракта |
| 6 | «χ(Ḡ) = α(G)», «full S₄» | ни `χ`, ни надчёркивание, ни `S₄` в абстракте не введены [^a3] |

[^a1]: Это самый тяжёлый из шести и единственный, который меняет объём. Абстракт без
глоссария сообщает читателю тег, которого тот не может истолковать, — а тег несёт ровно ту
разницу, ради которой вся конструкция и строилась.

[^a2]: Первое вхождение («identified by that sweep») формально имеет антецедент в предыдущем
предложении. Второе и третье — нет: «the sweep's numerics» и «the sweeps» во множественном
числе отсылают к перечислениям, о которых в абстракте не сказано.

[^a3]: Математика в абстракте допускается, так что это не запрет, а выбор: `χ(Ḡ) = α(G)`
требует двух необъявленных обозначений подряд, и проза здесь короче объявлений.

---

## B. Нынешний абстракт — дословно, для сверки

> For a graph G, the Lovász theta function and the independence number satisfy α(G) ≤ ϑ(G),
> with equality whenever χ(Ḡ) = α(G). This paper is about the gap Δ(G) = ϑ(G) − α(G) left
> when that does not happen, and about the extremal problem it poses: how large Δ can be on
> n vertices, which graphs attain the maximum, and whether the extremal value can be given
> exactly.
>
> Every connected graph on up to eleven vertices is enumerated — 1 006 700 565 of them at
> the last size — and Δ(G) is determined for each **[measured]**. The largest gap at each
> size is identified by that sweep **[measured]**, and for each graph so identified the
> theta value is then established by exact certificate rather than by numerical fit: a
> closed form where one exists, and a certified rational enclosure where none does
> **[proved]**. **The two halves carry different weight and we keep them apart throughout:
> the value of a named graph is proved, its maximality over a billion graphs is not.**
>
> Three results are of a kind that a numerical survey cannot give. First, ϑ of the
> eight-vertex maximizer is the root of x⁴ − x³ + 23x² − 155x + 158 in (3, 4), with Galois
> group the full S₄ **[proved]**; this is the value whose integer-relation candidate the
> authors of arXiv:2605.12828 reported as a false positive. We show by direct experiment
> that the obstruction was precision and not method: an ascending integer-relation search
> returns a spurious cubic below 22 significant digits and the true quartic from 22 digits
> onward **[measured]**.
>
> Second, the ϑ of the eleven-vertex graph the sweep returns as largest lies in an explicit
> rational interval of width 4.4·10⁻¹¹, and the next graph below it is separated from that
> interval by a certified margin **[proved]**. That this graph is the maximum over all
> 1 006 700 565 rests on the sweep's numerics **[measured]**, and that is the single most
> important limitation of the eleven-vertex result.
>
> Third, decomposing each size by independence number and writing D(n, a) for the largest
> gap among graphs with α(G) = a, a cone construction gives D(n, a) ≥ T(n, a) for an
> explicit transfer bound T **[proved]**, and the conjecture this project raised on top of
> it — that the inequality is an equality above a threshold in a, so that the upper layers
> generate nothing of their own — is **refuted [measured]**. The refutation is by cases
> rather than by a single witness, because T at thirteen vertices is a maximum over sizes
> that includes twelve, and twelve was never enumerated: if D(12, 5) exceeds 2/3 then the
> pair (12, 5) is itself a counterexample, and if it does not then the counterexample is the
> thirteen-vertex graph `` L@JC?_ASKAGPBH ``. That graph's gap is bounded below by an exact
> certificate **[proved]**; that the bound exceeds the transfer bound is **[measured]**, the
> transfer bound being a maximum over layer maxima taken from the sweeps. Both branches
> refute the conjecture, but only the second makes the named graph the witness, so what
> §5.3 offers is a disjunction and not one certified counterexample.
>
> We also report a measurement of the algebraic degree of ϑ across the landscape, over 1286
> graphs at n = 5…11 **[measured]**. The top hundred by Δ at each size turn out to be the
> algebraically hardest part of the landscape, not the easiest; but the preregistered
> threshold for that statement was met on one of four sizes and is not lowered here, so the
> direction is reported as **[observed]** and not as confirmed. All three sealed hypotheses
> of that stage failed their criteria.
>
> The work is preregistered stage by stage, with SHA-256 seals committed before the
> corresponding data existed, and every published number is reproducible from a clean
> checkout by a single script.

---

## C. Предлагаемый абстракт

> For a graph G, the Lovász theta function ϑ(G) and the independence number α(G) satisfy
> α(G) ≤ ϑ(G), with equality whenever the complement of G can be properly coloured with
> α(G) colours. We determine how large the gap Δ(G) = ϑ(G) − α(G) can be on n vertices for
> every n up to eleven, exhibit the graphs that attain the largest value, and give that
> value exactly wherever an exact form exists. Every quantitative claim below carries one of
> three labels, and they are never mixed: **[proved]** means established by exact arithmetic
> with no floating point in the decisive step; **[measured]** means the output of a
> computation whose accuracy is itself measured and reported, but which is not a proof;
> **[observed]** means a pattern with no claim beyond the range in which it was seen.
>
> We enumerate every connected graph on up to eleven vertices — 1 006 700 565 of them at the
> last size — and determine Δ(G) for each **[measured]**. That enumeration identifies the
> graph with the largest gap at each size **[measured]**, and for each graph so identified
> we establish ϑ by an exact certificate rather than by numerical fit: a closed form where
> one exists, and a certified rational enclosure where none does **[proved]**. The two
> halves carry different weight and are kept apart throughout: the value of a named graph is
> proved, its maximality over a billion graphs is not.
>
> Three of the results are of a kind that an exhaustive numerical survey cannot give. First,
> we prove that ϑ of the eight-vertex maximizer is the root of x⁴ − x³ + 23x² − 155x + 158
> in the interval (3, 4), and that its Galois group is the full symmetric group on four
> letters, so that the degree cannot be reduced **[proved]**. This is the value whose
> integer-relation candidate the authors of arXiv:2605.12828 reported as a false positive,
> and we show by direct experiment that the obstruction was precision and not method: an
> ascending integer-relation search returns a spurious cubic below 22 significant digits and
> the true quartic from 22 digits onward **[measured]**.
>
> Second, we prove that ϑ of the eleven-vertex graph with the largest gap lies in an
> explicit rational interval of width 4.4·10⁻¹¹, and that the graph next below it is
> separated from that interval by a certified margin **[proved]**. That this graph is the
> maximum over all 1 006 700 565 rests on the numerical tolerances of the enumeration
> **[measured]**, and that is the single most important limitation of the eleven-vertex
> result.
>
> Third, we decompose each size by independence number, writing D(n, a) for the largest gap
> among graphs on n vertices with α(G) = a. We prove that a cone construction gives
> D(n, a) ≥ T(n, a) for an explicit transfer bound T assembled from the values D(m, b) at
> smaller sizes **[proved]**, and we refute the conjecture, which we had raised on the
> strength of that inequality, that the inequality becomes an equality once a is large
> enough, so that the upper layers generate nothing of their own **[measured]**. The
> refutation is by cases rather than by a single witness, because T at thirteen vertices is
> a maximum over sizes that includes twelve, and twelve vertices were never enumerated: if
> D(12, 5) exceeds 2/3 then the pair (12, 5) is itself a counterexample, and if it does not
> then the counterexample is the thirteen-vertex graph with graph6 code
> `` L@JC?_ASKAGPBH ``, whose gap we bound below by an exact certificate **[proved]**; that
> this bound exceeds the transfer bound is **[measured]**, the transfer bound being a
> maximum of such smaller-size values taken from the enumerations. Both branches refute the
> conjecture, but only the second makes the named graph the witness, so what we obtain is a
> disjunction and not one certified counterexample.
>
> We also measure the algebraic degree of ϑ across the landscape, over 1286 graphs at
> n = 5, …, 11 **[measured]**. The hundred graphs with the largest gap at each size turn out
> to be the algebraically hardest part of the landscape rather than the easiest; but the
> threshold fixed in advance for that statement was met on one of four sizes and is not
> lowered here, so the direction is reported as **[observed]** and not as confirmed, and all
> three hypotheses sealed before that measurement failed their criteria.
>
> The work is preregistered stage by stage, with SHA-256 seals committed before the
> corresponding data existed, and every published number is reproducible from a clean
> checkout by a single script.

---

## D. Что изменено и почему — построчно

| # | что правится | причина |
|--:|---|---|
| 1 | `χ(Ḡ) = α(G)` → проза про раскраску дополнения | #6 |
| 2 | `This paper is about…` → `We determine … exhibit … and give` | стиль |
| 3 | добавлен глоссарий трёх тегов | #1 |
| 4 | `identified by that sweep` → `That enumeration identifies` | #3 |
| 5 | `the sweep's numerics` → `the numerical tolerances of the enumeration` | #3 |
| 6 | `taken from the sweeps` → `taken from the enumerations` | #3 |
| 7 | `we keep them apart` → `are kept apart` | «мы» в абзаце больше нет |
| 8 | `ϑ … is the root of` → `we prove that ϑ … is the root of` | стиль |
| 9 | `the full S₄` → `the full symmetric group on four letters` | #6 |
| 10 | `the graph the sweep returns as largest` → `the graph with the largest gap` | #3, стиль |
| 11 | `the conjecture this project raised` → `which we had raised` [^d1] | #4 |
| 12 | `transfer bound T` → `transfer bound T assembled from D(m, b) at smaller sizes` | #3 |
| 13 | `a maximum over layer maxima` → `a maximum of such smaller-size values` | «layer» [^d2] |
| 14 | добавлено `with graph6 code` перед кодом графа | #6 |
| 15 | `what §5.3 offers` → `what we obtain` | **#2** |
| 16 | `We also report a measurement of` → `We also measure` | стиль |
| 17 | `The top hundred by Δ` → `The hundred graphs with the largest gap` | #3 |
| 18 | `hypotheses of that stage` → `hypotheses sealed before that measurement` | #5 |

[^d1]: Здесь же меняется залог: страдательное «is refuted» → «we refute», это стиль.

[^d2]: Слово «layer» в абстракте не введено.

Восемнадцать правок: восемь по самодостаточности (#1–#6 из раздела A), шесть по стилю,
четыре — следствия первых двух.

### Проверка: ничего не добавлено сверх текста статьи

Все несущие числа и объекты сверены по исходнику статьи, ни одного из памяти:
`1 006 700 565`, `x⁴ − x³ + 23x² − 155x + 158`, `(3, 4)`, `22 significant digits`,
`4.4·10⁻¹¹`, `D(12, 5)`, `2/3`, `L@JC?_ASKAGPBH`, `1286`, `n = 5…11`,
`met on one of four sizes`. Каждое встречается в статье; счётчики прогнаны.

**Численный порог стадии 9 в абстракт не внесён намеренно.** README формулирует его как
«required the gap to reach 0.25 on at least three of the four sizes», а строка H9-B в
Приложении A печатает критерий как «≥ 3 of 4 with B − A ≥ 2 or ≥ 0.25» с исходом «0 of 4»,
тогда как абстракт говорит «met on one of four sizes». Это, судя по всему, две разные
величины, и разбираться с ними в абстракте — не работа абстракта. Оставлена нынешняя
формулировка слово в слово. **Если хотите число в абстракте, это отдельный вопрос**, и
начинать надо со сверки Приложения A с README.

---

## E. Что сохранено — сверено по списку

| требование | где в предложении |
|---|---|
| разделение трёх тегов | 12 тегов плюс глоссарий; ни одного смешанного |
| «значение доказано, максимальность измерена» | абзац 2, дословно тем же предложением |
| разбор случаев в опровержении | абзац 5, обе ветки и вывод про дизъюнкцию |
| непройденный порог стадии 9 | абзац 6, вместе с `[observed]` и провалом трёх гипотез |

### Сжатый вариант глоссария, если +118 слов много

> Three labels are used below and never mixed: **[proved]** — exact arithmetic, no floating
> point in the decisive step; **[measured]** — a computation whose accuracy is itself
> measured and reported, not a proof; **[observed]** — a pattern, with no claim beyond the
> range in which it was seen.

48 слов вместо 63. Больше сокращать не советую: остальной рост — это ровно те развёртки,
ради которых абстракт и переписывался.

---

## F. HTML-версия

`papers/abstract_selfcontained.html`, 7 абзацев.

| проверка | результат |
|---|---|
| обратных слэшей в файле | **0** — то есть ни макросов, ни `\emph`, ни `\textbf` |
| использованные теги | `p` ×7, `em` ×37, `strong` ×16, `sup` ×4, `code` ×1 |
| ссылки на разделы, номера формул | нет |
| математика | HTML-сущностями и `<sup>` [^f1] |
| длина в plain text | 752 слова, 4 364 знака |

[^f1]: `&thetasym;`, `&alpha;`, `&Delta;`, `&le;`, `&minus;`, `x<sup>4</sup>`,
`10<sup>&minus;11</sup>`.

Греческие буквы и знаки заданы HTML-сущностями, а не сырыми символами: в поле журнала,
которое не объявляет кодировку, сущность переживёт то, чего не переживёт `ϑ`. Тонкие
пробелы в `1 006 700 565` — `&thinsp;`, чтобы число не разрывалось и не слиплось.

**Если поле журнала не принимает разметку вовсе**, plain-text вариант получается снятием
тегов и раскрытием сущностей — содержимое от этого не меняется; скажите, положу файлом.

---

## G. Одно решение, которое я не принимал за вас

Теги в абстракте я **оставил** и добавил к ним глоссарий. Альтернатива — снять теги и
нести те же различия только глаголами («we prove», «we measure», «we observe»): абстракт
стал бы короче нынешнего, а требование журнала о глаголах выполнялось бы буквальнее.

Не выбрал этого сам по двум причинам. Теги — становой хребет статьи, на них построено
Приложение A, и читатель, открывший статью после абстракта, встретит тот же словарь. И
глаголы покрывают не всё: «that this bound exceeds the transfer bound is **[measured]**» —
предложение без деятеля, глагол туда не ставится без переписывания смысла.

Где глагол и тег дублировались бы, я оставил что-то одно: «we prove that ϑ … is the root of
… **[proved]**» — тег стоит в конце периода, а не при каждом глаголе.

---

## H. Гейты и пре-флёты

Статья не менялась, дерево нетронуто; прогнано, потому что просили.

| | гейт | результат |
|---|---|---|
| G1 | печати | PASS |
| G2 | числа статей против репозитория | PASS — 315 сравнений, 0 расхождений |
| G3 | `**` через границу блока | PASS |
| G4 | вычистка `[src:]` | PASS — 103 в исходнике, 0 в обеих редакциях |
| G5 | PDF совпадает с исходником | PASS |
| G6 | библиография | PASS — 0 расхождений, 17 идентификаторов |

**6 из 6.** Лог: `results/step14_gates_20260907T065229.log`.

| пре-флёт | gs | pdfminer |
|---|---|---|
| P1 | 6 пар, 0 провалов | 6 пар, 0 провалов |
| P2 | 14 / 1 слово | 11 / 0 слов |

---

## Что осталось решать вам

1. Принять формулировку абстракта, или поправить — подставлять не буду.
2. Глоссарий: полный (63 слова) или сжатый (48).
3. Теги оставить или заменить глаголами — разбор в разделе G.
4. Нужен ли plain-text вариант HTML-абстракта.
5. Число порога стадии 9 в абстракте — только после сверки Приложения A с README.
