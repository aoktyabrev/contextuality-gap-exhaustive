# SOURCES — QUADC5

Каждое внешнее число и каждое утверждение о содержании чужой работы в этом проекте
появляется здесь со ссылкой, датой обращения и **дословной цитатой из выгрузки,
лежащей в `sources/`**. Ничего здесь не воспроизведено по памяти. Где текстовый слой
PDF ломает глифы, ломка оставлена видимой, а чтение помечено. Основной источник цитат —
LaTeX-исходник статьи с arXiv (`sources/eprint_2605.12828/paper.tex`), потому что он
даёт списки рёбер и коды графов без искажений слоя PDF.

Все обращения: **2026-08-19**, `curl`/`git clone`, выгрузки в `sources/`.

---

## S1 — arXiv:2605.12828 (статья, на которой стоит калибровка 0.a)

U. Tamer, Ö. E. Müstecaplıoğlu, A. Dizdar, Z. Gedik,
*The Quad-C₅ Graph: Maximum Contextuality Gap on Eight Vertices*.
https://arxiv.org/abs/2605.12828 — обращение 2026-08-19.

История подачи со страницы abs (`sources/arxiv_2605.12828_abs.html`):

> Submission history From: Ugur Tamer [ view email ]
> [v1] Tue, 12 May 2026 23:50:25 UTC (16 KB)
> [v2] Sun, 31 May 2026 16:33:09 UTC (24 KB)

Выгружена **v2** (то, что arXiv отдаёт по умолчанию на дату обращения). Датировка на
первой странице PDF: «(Dated: June 2, 2026)» — на два дня позже подачи v2; расхождение
записано, но ни на что не влияет.

Выгрузки: `sources/arxiv_2605.12828.pdf` (13 страниц), `sources/arxiv_2605.12828.pdftxt`
(извлечение pypdf, содержит 7 нулевых байт), `sources/arxiv_2605.12828.txt` (то же без
нулевых байт, 1282 строки), `sources/arxiv_2605.12828_abs.html`,
`sources/eprint_2605.12828/paper.tex` (LaTeX-исходник, 1655 строк).

### S1.1 — определение зазора (несущее определение всего проекта)

`paper.tex` строки 140–145:

> The contextuality gap
> `\begin{equation} \De(G) = \vt(G) - \al(G) \label{eq:gap_intro} \end{equation}`
> measures the separation between quantum and noncontextual descriptions within

где макросы, `paper.tex` строки 20–22: `\newcommand{\vt}{\vartheta}`,
`\newcommand{\al}{\alpha}`, `\newcommand{\De}{\Delta}`.

Контекст — неравенство CSW, `paper.tex` строки 134–139:

> `\begin{equation} \al(G) \leq \sum_{i\in V}p_i \leq \vt(G), \end{equation}`
> where `$\al(G)$` is the independence number, giving the noncontextual bound,
> and `$\vt(G)$` is the Lov\'{a}sz theta number, giving the
> projective quantum bound

Отсюда: ϑ считается для **того же** графа G, для которого считается α, рёбра G — это
отношения исключительности, и ϑ ≥ α. Знак зазора неотрицателен по построению.

### S1.2 — SDP, который надо реализовать

`paper.tex` строки 224–232:

> For a graph `$G$` on `$n$` vertices with edge set `$E$`, the Lov\'{a}sz theta
> function is given by the semidefinite program
> `\begin{equation} \vt(G) = \max_{\substack{X\succeq 0,\;\Tr(X)=1\\ X_{ij}=0\;\forall(i,j)\in E}}\; \mathbf{1}^\top X\,\mathbf{1}, \label{eq:sdp} \end{equation}`
> over the cone of `$n\times n$` positive semidefinite matrices.

и строки 242–245:

> The Lov\'{a}sz sandwich theorem gives `$\al(G)\leq\vt(G)\leq\chi(\bar{G})$`.
> The relaxation over real vectors is tight: `$\vt(G)$` equals the maximum
> in Eq.~\eqref{eq:orth_rep} even when restricted to `$|v_i\rangle\in\mathbb{R}^d$`.

### S1.3 — определение минимальной размерности d\*

`paper.tex` строки 249–260:

> `\begin{equation} \eta_d(G) = \max_{\substack{\{|v_i\rangle\}\subset\mathbb{R}^d,\; \|v_i\|=1,\\\langle v_i|v_j\rangle=0\;\forall(i,j)\in E}} \lmax\!\!\left(\sum_{i=1}^n |v_i\rangle\!\langle v_i|\right), \end{equation}`
> with `$\eta_d(G)\nearrow\vt(G)$` as `$d\to n$`.
> The minimum dimension `$d^*$` is
> `\begin{equation} d^*(G) = \min\{d : \eta_d(G)>\al(G)\}. \end{equation}`

**Читается так:** d\* определён через строгое превышение α, а не через достижение ϑ.
Это невыпуклая задача (см. S1.9 — сами авторы называют полученные d\*=4 «numerically
indicated»). Для брифа 0.d «минимальная размерность, в которой реализуется оптимальное
ортогональное представление» — это d\* в этом смысле.

### S1.4 — опорные значения n=5 и n=7

`paper.tex` строки 410–422:

> For `$n=5$`, the maximum contextuality gap is achieved by the five-cycle `$C_5$`
> (the KCBS exclusion graph):
> `\begin{equation} \al(C_5)=2,\quad\vt(C_5)=\sqrt{5},\quad\De(C_5)=\sqrt{5}-2\approx0.236. \end{equation}`
> For `$n=7$`, the maximum is the seven-cycle `$C_7$`, which
> we verify by exhaustive SDP search over all 853 connected non-isomorphic
> `$n=7$` graphs using the same pipeline:
> `\begin{equation} \vt(C_7)=\frac{7\cos(\pi/7)}{1+\cos(\pi/7)}\approx3.318,\quad \De(C_7)\approx0.318. \end{equation}`
> Both `$C_5$` and `$C_7$` are qutrit witnesses (`$d^*=3$`).

Таблица иерархии, `paper.tex` строки 1326–1341 (`\label{tab:hierarchy}`), даёт те же
значения с пятью знаками:

> `$C_5$` (KCBS) & 5 & 2 & 2.23607 & 0.23607 & 3
> `$C_7$`        & 7 & 3 & 3.31767 & 0.31767 & 3
> Wagner `$W$`   & 8 & 3 & 3.41421 & 0.41421 & 4`$^\dagger$`
> **Quad-C₅**    & 8 & 3 & 3.46784 & **0.46784** & 3
> `\noindent $^\dagger$ Numerically indicated.`

### S1.5 — топ-10 на n=8

`paper.tex` строки 445–461 (`\label{tab:n8_top10}`), колонки Rank / Note / |E| / α / ϑ / Δ / ϑ/α:

> 1  & \QC\ (`$n{=}8$` gap max)        & 10 & 3 & 3.46784 & 0.46784 & 1.15595
> 2  &                              & 11 & 3 & 3.43845 & 0.43845 & 1.14615
> 3  & Wagner `$W$`                   & 12 & 3 & 3.41421 & 0.41421 & 1.13807
> 4  &                              & 11 & 3 & 3.37228 & 0.37228 & 1.12409
> 5  &                              & 12 & 3 & 3.37228 & 0.37228 & 1.12409
> 6  &                              & 10 & 3 & 3.37228 & 0.37228 & 1.12409
> 7  & `$\dagger$` CHSH-type graph     & 16 & 2 & 2.34315 & 0.34315 & 1.17157
> 8  &                              & 11 & 3 & 3.33804 & 0.33804 & 1.11268
> 9  &                              & 17 & 2 & 2.33804 & 0.33804 & 1.16902
> 10 &                              & 18 & 2 & 2.33333 & 0.33333 & 1.16667

и текст, строки 428–430:

> \QC\ achieves `$\De=0.46784$`, exceeding the Wagner graph `$W$`
> (Rank~3) by `$0.46784-0.41421=0.05363$`, while using only 10 edges compared
> to `$W$`'s 12.

**Ранги 4, 5 и 6 вырождены по Δ** (все три 0.37228) — значит «второй-третий по списку»
из брифа проверяемы, а вот ранги 4–6 упорядочены не зазором, и совпадение порядка на
них требовать нельзя. Записано до счёта.

### S1.6 — канонический код графа-победителя и его список рёбер

`paper.tex` строки 466–476:

> The graph6 canonical encoding of this graph is
> `\verb|GCQb`o|`, which we retain as a reproducibility identifier.
> \QC\ has vertex set `$V=\{0,1,\ldots,7\}$` and edge set
> `\begin{align} E = \{&(0,3),(0,5),(1,4),(1,6),(2,5),(2,6),\nonumber\\ &(2,7),(3,6),(3,7),(4,7)\}. \end{align}`
> Its degree sequence is `$(2,2,2,2,3,3,3,3)$`: vertices `$\{0,1,4,5\}$` have
> degree~2 (``leaf'' nodes) and vertices `$\{2,3,6,7\}$` have degree~3
> (``hub'' nodes).

**Шестой символ кода — обратный апостроф `` ` `` (ASCII 96), а не апостроф `'`
(ASCII 39).** В графе6 допустимы только символы 63…126, так что `'` был бы
невалиден. Код: `` GCQb`o ``. В брифе он записан как `GCQb'o` — это опечатка
транслитерации, зафиксирована здесь и в `REPORT.md` §отклонения.

Тот же код в данных авторов, `sources/quadc5_authors_repo/all_n8_results.csv` строка 2:

> `1,GCQb`o,3,3.46784373,0.46784373,10,1.1102230246251565e-16,optimal`

### S1.7 — структура из перекрывающихся пятиугольников (предмет 0.d)

`paper.tex` строки 544–547:

> A defining structural feature is that \QC\ contains exactly four
> induced five-cycles (KCBS pentagons), listed in Table~\ref{tab:c5_subgraphs}.
> Crucially, \emph{every} one of the 10 edges belongs to exactly two of the
> four `$C_5$` subgraphs---a perfect two-fold edge coverage.

Таблица `\label{tab:c5_subgraphs}`, `paper.tex` строки 1243–1256:

> `$C_5^{(1)}$` & `$\{0,2,3,5,6\}$` & `$(0,3),(0,5),(2,5),(2,6),(3,6)$`
> `$C_5^{(2)}$` & `$\{0,2,3,5,7\}$` & `$(0,3),(0,5),(2,5),(2,7),(3,7)$`
> `$C_5^{(3)}$` & `$\{1,2,4,6,7\}$` & `$(1,4),(1,6),(2,6),(2,7),(4,7)$`
> `$C_5^{(4)}$` & `$\{1,3,4,6,7\}$` & `$(1,4),(1,6),(3,6),(3,7),(4,7)$`

и структурное описание, `paper.tex` строки 477–482:

> The graph is neither regular nor vertex-transitive.
> The four hub nodes `$\{2,3,6,7\}$` form a complete bipartite subgraph
> `$K_{2,2}$` (bipartition `$\{2,3\}\times\{6,7\}$`), while the leaf nodes
> attach as two pendant paths `$3{-}0{-}5{-}2$` and `$6{-}1{-}4{-}7$`,
> each bridging one hub pair through two degree-2 vertices.

**Это операционализируемо:** «четыре индуцированных C₅» + «каждое ребро ровно в двух
из них». Обе величины считаются и переносятся на n=9 без доопределений.

### S1.8 — наблюдение «оптимум разреженнее эталона» (предмет 0.d)

`paper.tex` строки 649–660:

> The main surprise is that \QC\ achieves a larger contextuality
> gap than `$W$` with \emph{two fewer edges}.
> Adding an edge to an exclusion graph imposes an additional orthogonality
> constraint in Eq.~\eqref{eq:sdp}, generically reducing `$\vt(G)$` while
> leaving `$\al(G)$` unchanged or reducing it.
> Naively, fewer edges should correlate with a smaller gap.
> The fact that the optimal graph is sparser than the previously leading example points
> to a more efficient contextuality geometry: the four interlocking KCBS
> pentagons in \QC\ encode more quantum advantage per edge than
> the symmetric 3-regular structure of `$W$`.

**Точная формулировка наблюдения:** оно сделано на одном сравнении (Quad-C₅ 10 рёбер
против Вагнера 12), а не как тренд по всему списку. В топ-10 из S1.5 числа рёбер идут
10, 11, 12, 11, 12, 10, 16, 11, 17, 18 — монотонности нет. Перенос «оптимум разреженнее»
в тренд «|E| против ранга» — это уже наша конструкция, и она так и помечается.

### S1.9 — что в статье получено численно, а не доказано (границы калибровки)

`paper.tex` строки 310–330 (метод SDP):

> We solve Eq.~\eqref{eq:sdp} using CVXPY with the
> SCS solver for bulk screening of all 11{,}117
> connected graphs; SCS provides typical precision of `$10^{-4}$--$10^{-6}$`,
> sufficient for ranking.
> The top 50 candidates were re-solved with the CLARABEL solver
> (precision `$\sim\!10^{-10}$--$10^{-12}$`), whose values are reported
> in all tables.
> For every graph in the top 50, the SCS--CLARABEL discrepancy is
> `$|\vt_\text{SCS}-\vt_\text{CLARABEL}|<10^{-7}$` and the CLARABEL primal
> feasibility residual satisfies `$r_p<4\times10^{-10}$`, providing
> numerical evidence against artefacts.
> The bulk scan completed in under four minutes on a standard laptop CPU.

`paper.tex` строки 574–586 (оговорка про d\*):

> We note that the claim `$\eta_3(W)=\al=3$` is a \emph{lower-bound} result:
> the optimization confirms that the best 3D representation found attains
> `$\lmax=\al$`, but without an SDP upper-bound verification one cannot rule out
> a 3D configuration with `$\lmax>3$` that the heuristic failed to find.
> [...] a formal `$d^*=4$` proof remains an open question.

`paper.tex` строки 630–634 (про замкнутую форму ϑ):

> By contrast, the candidate polynomial for `$\vt(\QC)$`
> at 15-digit precision has `$r\approx20\gg1$` and is a false positive.
> A reliable closed form for `$\vt$` requires a high-precision solver such as
> SDPA-GMP at `$\geq30$` significant digits.

**Следствие для нас:** замкнутой формы ϑ(Quad-C₅) в статье нет; сверяться можно только
с числом 3.46784. Значения d\*=4 у авторов — нижние оценки от эвристики, не доказательства;
любой наш d\*, полученный тем же способом, наследует ту же оговорку.

### S1.10 — заявление о доступности данных

`paper.tex` строки 901–908:

> All graph data derive from the publicly available McKay database
> (`\texttt{graph8.g6}`, `\url{https://users.cecs.anu.edu.au/~bdm/data/}`).
> Complete edge lists are given in Table~\ref{tab:edgelists} (Appendix~\ref{app:tables});
> All Python scripts and data files are publicly available at
> `\url{https://github.com/ugurtamerphys/quad-c5-contextuality}` and archived on
> Zenodo~\cite{Tamer2026zenodo}.

Библиография, `paper.tex` строки 1647–1651:

> `\bibitem{Tamer2026zenodo}` U.~Tamer, ... \emph{Quad-C5 contextuality: code and data},
> Zenodo (2026), `\doi{10.5281/zenodo.20465134}`.

### S1.11 — списки рёбер топ-6 (нужны для сверки рангов 2–6)

`paper.tex` строки 1396–1416 (`\label{tab:edgelists}`), колонки Rank / Δ / d\* / |E| / список:

> 1 & 0.46784 & 3 & 10 & `$(0,3),(0,5),(1,4),(1,6),(2,5),(2,6),(2,7),(3,6),(3,7),(4,7)$`
> 2 & 0.43845 & 3 & 11 & `$(0,3),(0,5),(1,4),(1,5),(1,7),(2,5),(2,6),(2,7),(3,6),(3,7),(4,6)$`
> 3 (Wagner `$W$`) & 0.41421 & 4`$^\dagger$` & 12 & `$(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,7),(7,0),(0,4),(1,5),(2,6),(3,7)$`
> 4 & 0.37228 & 3 & 11 & `$(0,3),(0,5),(0,7),(1,4),(1,6),(2,5),(2,6),(2,7),(3,6),(3,7),(4,7)$`
> 5 & 0.37228 & 4`$^\dagger$` & 12 & `$(0,3),(0,5),(1,4),(1,5),(1,6),(2,5),(2,6),(2,7),(3,6),(3,7),(4,7),(5,7)$`
> 6 & 0.37228 & 3 & 10 & `$(0,3),(0,4),(0,7),(1,4),(1,5),(2,5),(2,6),(2,7),(3,6),(4,7)$`

Ранг 3 задан как цикл 0-1-…-7-0 плюс четыре главные диагонали — это лестница Мёбиуса
`$M_8$`, она же граф Вагнера `$V_8$`. Определение берётся отсюда, а не по памяти.

### S1.12 — как авторы перечисляли графы

`paper.tex` строки 286–292:

> McKay's database (`\texttt{graph8.g6}`) contains all
> 12{,}346 non-isomorphic simple graphs on `$n=8$` vertices;
> of these, 11{,}117 are connected (OEIS A001349).
> We retrieved all graphs, filtered for connectivity, and applied the
> analysis pipeline to the connected subset.
> Non-isomorphic graphs on `$n=5$` and `$n=7$` were obtained from NetworkX's
> Graph Atlas.

и строки 302–306 (α):

> For each graph `$G$` we compute `$\al(G)=\omega(\bar{G})$` via maximum-weight
> clique search on the complement, implemented in NetworkX.
> For `$n\leq8$` this is exact; we cross-validated all 11{,}117 results by
> independent brute-force enumeration of all `$2^8=256$` vertex subsets,
> finding perfect agreement across every graph.

---

## S2 — репозиторий авторов (код, который надо прогнать на своей машине)

https://github.com/ugurtamerphys/quad-c5-contextuality — обращение 2026-08-19,
`git clone --depth 50` в `sources/quadc5_authors_repo/`.

HEAD на дату обращения:

> `bfacfd098be18f84bf332547be634db059978dcb 2026-05-30 18:57:11 +0300 ugurtamerphys Read ME`

Файлы (все в корне): `certification.py` (465 строк), `noise_robustness.py` (99),
`dual_certificate.py` (97), `graph8.g6` (12346 строк), `all_n8_results.csv` (11118 строк
с заголовком), `top50_certification.csv`, `certified_intervals.csv`,
`eta3_certification.csv`, `README.md`.

### S2.1 — архив Zenodo идентичен GitHub

Zenodo record 20465134 (`sources/zenodo_20465134.json`), обращение 2026-08-19:

> `"title": "ugurtamerphys/quad-c5-contextuality: First release"`,
> `"doi": "10.5281/zenodo.20465134"`, `"publication_date": "2026-05-30"`,
> файл `ugurtamerphys/quad-c5-contextuality-v1.0.0.zip`, 204502 байт.

Распакован в `sources/zenodo_extract/ugurtamerphys-quad-c5-contextuality-bfacfd0/`.
Побайтовое сравнение всех шести содержательных файлов (`certification.py`,
`dual_certificate.py`, `noise_robustness.py`, `all_n8_results.csv`,
`top50_certification.csv`, `graph8.g6`) с клоном GitHub: **совпадение по всем шести**.
Суффикс каталога `bfacfd0` совпадает с HEAD клона. Архив и репозиторий — одно и то же
состояние; расхождения «Zenodo против GitHub» нет.

### S2.2 — README расходится с раскладкой репозитория

`sources/quadc5_authors_repo/README.md`, таблица содержимого, называет пути
`data/all_n8_results.csv`, `data/top50_certification.csv`,
`data/certified_intervals.csv`, `data/eta3_certification.csv`:

> | `data/all_n8_results.csv` | Independence number and Lovász theta for all 11,117 connected 8-vertex graphs |

Каталога `data/` в репозитории нет — все CSV лежат в корне. Расхождение косметическое,
но записано, потому что «прогнать код авторов» упирается в такие мелочи.

### S2.3 — что именно считает `certification.py`

`sources/quadc5_authors_repo/certification.py` строки 82–95:

> ```
> def lovasz_theta_with_residuals(G, solver):
>     n = G.number_of_nodes()
>     nodes = sorted(G.nodes())
>     idx = {v: i for i, v in enumerate(nodes)}
>     X = cp.Variable((n, n), PSD=True)
>     cons = [cp.trace(X) == 1]
>     for u, v in G.edges():
>         cons += [X[idx[u], idx[v]] == 0]
>     prob = cp.Problem(cp.Maximize(cp.sum(X)), cons)
> ```

Это буквально уравнение (1) из S1.2: `cp.sum(X)` = 1ᵀX1, `PSD=True` в CVXPY влечёт
симметричность. Наша реализация обязана решать ту же задачу, но написана независимо.

Строки 29–47 — два независимых способа для α (клика в дополнении и полный перебор
подмножеств), тот же приём, что предписывает правило репозитория.

### S2.4 — опорные числа авторов из их же данных (не из статьи)

`sources/quadc5_authors_repo/all_n8_results.csv`, строки 2–5
(заголовок `rank,graph6,alpha,theta_scs,delta_scs,edges,pr_scs,status_scs`):

> `1,GCQb`o,3,3.46784373,0.46784373,10,1.1102230246251565e-16,optimal`
> `2,GCR`r_,3,3.43844718,0.43844718,11,1.7257093251300215e-14,optimal`
> `3,GCrb`o,3,3.41421356,0.41421356,12,5.687828984040464e-14,optimal`
> `4,GCRb`w,3,3.37228133,0.37228133,12,2.5138757657234343e-18,optimal`

**Расхождение статья ↔ данные, найденное до всякого счёта:** таблица S1.5 даёт рангу 4
одиннадцать рёбер (`4 & 0.37228 & 3 & 11`), а CSV — двенадцать (`...,0.37228133,12,...`).
Список рёбер ранга 4 в S1.11 содержит 11 пар, список ранга 5 — 12 пар. То есть в CSV
на четвёртом месте стоит граф, который в статье пятый, и наоборот. Полные строки CSV
(`` GCRb`w ``, `GCQbdo`, `` GCp`dO ``) дают |E| = 12, 11, 10 при Δ_CLARABEL =
0.37228136, 0.37228134, 0.37228132 — три значения совпадают в пределах 2e-8, то есть
внутри собственной погрешности солвера авторов, но не побитово. Перестановка рангов 4 и 5
между статьёй и данными есть перестановка внутри группы численно неразличимых значений,
а не противоречие в числах. Записано как факт до начала работы, как требует бриф.
Следствие для гейта: требовать совпадения порядка ниже ранга 3 нельзя, а вот **множество**
{ранг 4, ранг 5, ранг 6} проверяемо как множество.

`sources/quadc5_authors_repo/top50_certification.csv`, строка 2, даёт CLARABEL-значение
для победителя:

> `1,GCQb`o,3,3.46784373,3.46784377,0.46784373,0.46784377,10,...,optimal,optimal`

то есть ϑ_SCS = 3.46784373 и ϑ_CLARABEL = 3.46784377; разница 4.4e-8. Статья печатает
3.46784. Все три согласованы в пределах 1e-6, и допуск гейта 0.a именно этим и
обоснован (см. `PREREGISTRATION.md` §0.a).

---

## S3 — база графов Маккея (первичный вход конвейера)

https://users.cecs.anu.edu.au/~bdm/data/ — обращение 2026-08-19, `curl`.
Выгрузки: `sources/mckay_graph7c.g6`, `sources/mckay_graph8c.g6`, `sources/mckay_graph9c.g6`.

Подсчёт строк в выгрузках (`wc -l`), **проверено самостоятельно, а не принято из брифа**:

| файл | строк | что это |
|---|---:|---|
| `mckay_graph7c.g6` | 853 | связные неизоморфные простые графы на 7 вершинах |
| `mckay_graph8c.g6` | 11 117 | то же на 8 вершинах |
| `mckay_graph9c.g6` | 261 080 | то же на 9 вершинах |

Числа 853 и 11 117 совпадают с тем, что заявляет статья (S1.4, S1.12). Число 261 080
совпадает с числом из брифа; бриф требовал не принимать его на слово — оно получено
здесь из независимой выгрузки. Файл `graph8.g6` авторов (12 346 строк, все графы на 8
вершинах, не только связные) — из того же источника, что подтверждает S1.10.

---

## S4 — аналитические значения для калибровки SDP

Значения ниже используются как эталон для допуска SDP. Формула для циклов взята из S1.4
(она напечатана в статье для C₇ в общем виде через n). Значения ϑ(Cₙ) для нечётного n:

ϑ(Cₙ) = n·cos(π/n) / (1 + cos(π/n)) — `paper.tex` строка 419, записана для n=7.

Формулу для полных и пустых графов статья не печатает; она берётся из теоремы Ловаса о
сэндвиче, процитированной в S1.2: α(G) ≤ ϑ(G) ≤ χ(Ḡ). Для полного графа Kₙ имеем
α = 1 и χ(K̄ₙ) = χ(пустой) = 1, откуда ϑ(Kₙ) = 1 зажат между равными границами. Для
пустого графа Ēₙ имеем α = n и χ(Kₙ) = n, откуда ϑ = n. **Оба значения выведены здесь
из процитированного неравенства, а не взяты по памяти.**

Графы Кнезера из брифа: значение ϑ(K(n,k)) = C(n-1, k-1) в источниках этого проекта не
процитировано. Оно помечается **UNVERIFIED** и в решающих сравнениях не участвует;
вместо него калибровка SDP опирается на циклы, полные и пустые графы, где вывод есть
выше. Если понадобится — берётся частный случай C₅ = K(5,2), который уже покрыт формулой
циклов.

---

# Stage 1 — дополнение к источникам

Обращения **2026-08-19** (тот же день, что и Stage 0), выгрузки в `sources/`.

## S5 — nauty / geng (генератор для 1.a)

B. D. McKay, A. Piperno, *nauty and Traces*.
Дистрибутив: https://users.cecs.anu.edu.au/~bdm/nauty/ — обращение 2026-08-19.
Выгрузка: `sources/nauty2_9_3.tar.gz`,
SHA-256 `9fc4edae04f88a0f5883985be3b39cf7f898fd6cc96e96b9ee25452743cc1b5b`.
Собрано из исходников в `build/nauty2_9_3` (`./configure && make geng`), потому что
пакета в системе нет и сайт pallini.di.uniroma1.it на дату обращения недоступен
(`curl` возвращает HTTP 000).

Версия из `build/nauty2_9_3/nauty.h` строка 606:

> `#define NAUTYVERSIONID (29300+HAVE_TLS)  /* 10000*version + HAVE_TLS */`

то есть 2.9.3.

**S5.1 — что делают ключи, использованные здесь.** `./geng --help`:

> `     -c    : only write connected graphs`
> `     -u    : do not output any graphs, just generate and count them`
> `     -l    : canonically label output graphs`
> `     -P    : only generate perfect graphs`
> `     -q    : suppress auxiliary output (except from -v)`

и про распараллеливание:

> ` res/mod splitting is controlled by two parameters -X# and -x# whose default`
> ` values are displayed when splitting is used. Increasing them will make the`
> ` division into parts more even at the expense of more overhead, but you must`
> ` use the same values for all parts. Splitting obeys the laws of modular`
> ` arithmetic, for example 3/7 is the union of 3/14 and 10/14`

**Читается так, и это ловушка, записанная до счёта:** без `-l` geng выдаёт графы
в той нумерации, в какой они породились, а не в канонической. Коды graph6 тогда
законно отличаются от опубликованных `graph9c.g6`, хотя множество классов изоморфизма
то же. Гейт 1.a поэтому формулируется в двух чтениях (см. `PREREGISTRATION_STAGE1.md` §1.a).

**S5.2 — независимая проверка отсева.** Ключ `-P` («only generate perfect graphs»)
даёт распознавание совершенных графов, написанное не нами. Он используется как
внешняя сверка нашего `quadc5/perfect.py`, которого в Stage 0 не с чем было сверить.
Замечание: определение совершенства у geng мы не читали в исходниках, поэтому
совпадение счётчиков — свидетельство, а не доказательство, и так и отчитывается.

**S5.3 — тривиальная проверка работоспособности.** `./geng -c 5 -u`:

> `>Z 21 graphs generated in 0.00 sec`

21 — известное число связных графов на 5 вершинах (OEIS A001349), совпадает.

## S6 — числа, которые Stage 1 обязан подтвердить сам

Stage 0 подтвердил собственной выгрузкой 853 / 11 117 / 261 080 (S3). Число
**11 716 571** для связных графов на 10 вершинах взято из брифа Stage 1 и на момент
написания предрегистрации **не подтверждено**: оно помечается UNVERIFIED и
подтверждается или опровергается прогоном `geng -c 10 -u` в блоке 1.a. Файл
`graph10.g6` намеренно не скачивается — бриф требует генерации потоком.

---

# Stage 2 — дополнение к источникам

Обращения **2026-08-20**.

## S7 — инструменты произвольной точности

**Что выбрано и почему не SDPA-GMP.** Бриф 2.a называет SDPA-GMP как один из вариантов.
На этой машине он **недоступен без сборки цепочки зависимостей от исходников**:
системного пакета `sdpa` нет (`apt-cache policy sdpa` → `Installed: (none)`), заголовков
`/usr/include/gmp.h` и `/usr/include/mpfr.h` нет, прав root нет. Сборка SDPA-GMP
потребовала бы сначала собрать GMP и MPFR, то есть внести в проект три крупные
непроверенные зависимости ради величины, которая по условию задачи является **только
входом для поиска**, а не результатом.

Выбрано: **собственный уточнитель на mpmath 1.3.0**, стартующий с двойной точности и
доводящий решение методом Ньютона по условиям Каруша—Куна—Таккера. Обоснование
записано до прогона:

1. mpmath уже является зависимостью проекта, чистый Python, без сборки.
2. Ньютон на системе ККТ сходится квадратично: число верных знаков удваивается за
   итерацию, так что 60+ знаков достигаются за 4–5 шагов от двойной точности.
3. **Главное.** Итог стадии — точный сертификат (2.c), который проверяется в
   рациональной и алгебраической арифметике и **не зависит от того, каким солвером
   найден кандидат**. Доверие к высокоточному солверу не является несущим: он
   поставляет гипотезу, а не доказательство. Поэтому цена ошибки в нём — потерянное
   время, а не неверный результат. Ровно по этой причине тратить силы на сборку
   SDPA-GMP нецелесообразно, а калибровочный гейт 2.a всё равно обязателен.

Возможности mpmath, проверенные на игрушечных входах до запечатывания предрегистрации:
`svd_r`, `eigsy`, `qr_solve`, `lu_solve`, `cholesky`, `pslq` — все присутствуют.
PSLQ на числе Пластика 1.3247179572447460259609088544780973407344040569017333645340150503
вернул `[1, 1, 0, -1]`, то есть t³ = t + 1, и вернул `None` при попытке степени 2 —
и находит настоящее соотношение, и не выдумывает лишнего.

## S8 — точная алгебраическая арифметика

sympy 1.14.0. Используются:
- `CRootOf(p, k)` — сертифицированная изоляция вещественных корней. Проверено:
  для `x³ − x − 1` даёт изолирующий интервал с **рациональными** концами
  (тип `PythonMPQ`), то есть пригодный для строгой интервальной арифметики без
  плавающей точки.
- `QQ.algebraic_field(θ)` — арифметика в числовом поле; на проверке
  `θ² + 3/7` вычислено точно.

**Что именно берётся на веру и что нет.** От sympy берётся только изолирующий интервал
с рациональными концами. Всё остальное — сложение, умножение, обращение, определение
знака — реализовано в `quadc5/numfield.py` на дробях `fractions.Fraction`, и знак
элемента определяется **точно**: сначала проверка на ноль по вектору координат (базис
1, θ, …, θ^{d−1}), затем, если элемент ненулевой, сужение изолирующего интервала
делением пополам с точным рациональным вычислением знака минимального многочлена, пока
интервальная оценка значения не перестанет содержать ноль. Плавающая точка в этот слой
не входит вовсе.

## S9 — уже доказанные значения, на которых калибруется солвер (гейт 2.a)

Все четыре получены в стадиях 0 и 1 этого же репозитория и лежат в `results/`:

| граф | ϑ | степень поля | где доказано |
|---|---|---|---|
| C₅ (`DUW`) | √5 | 2 | `REPORT.md`, тождество 5cos(π/5)/(1+cos(π/5)) = √5 |
| C₇ (`` FCp`_ ``) | 7cos(π/7)/(1+cos(π/7)) | **3** | формула из S1.4, `paper.tex` строка 419 |
| `HCRbdO{` (n=9) | 11/3 | 1 | `runners/certify_n9_max.py`, точный примал+дуал |
| `` ICRb`yiu? `` (n=10) | 3 + √2⁄2 | 2 | `runners/certify.py`, точный примал+дуал |

C₇ — единственный из четырёх с полем степени 3, и потому он же служит проверкой всего
аппарата высших степеней: если машинерия 2.b+2.c не воспроизводит **уже известный**
кубический случай, к боевым графам она не допускается.

## S10 — повторная сверка с arXiv:2605.12828, обращение 2026-08-20

Бриф релиза предполагал, что источники брались по версии более ранней, чем v2.
**Это не так.** Проверено побайтово: `curl https://arxiv.org/e-print/2605.12828`
на 2026-08-20 отдаёт файл, идентичный выгрузке `sources/arxiv_2605.12828_eprint`,
сделанной 2026-08-19 (`cmp` без расхождений). Страница abs на обе даты перечисляет
ровно две версии, v1 и v2. То есть весь проект с самого начала цитировал v2, и
пересматривать нечего. Тем не менее четыре названных в брифе пункта перепроверены
явно, по той же выгрузке:

1. **Опорные значения** — таблица `tab:hierarchy` без изменений:
   C₅ 2.23607 / 0.23607, C₇ 3.31767 / 0.31767, Wagner 3.41421 / 0.41421,
   Quad-C₅ 3.46784 / **0.46784**.
2. **Код графа-победителя** — `paper.tex` строки 466–467, без изменений:
   > The graph6 canonical encoding of this graph is `\verb|GCQb`o|`, which we retain
   > as a reproducibility identifier.
3. **Формулировка про PSLQ** — на месте, `paper.tex` строки 634–638:
   > By contrast, the candidate polynomial for `$\vt(\QC)$` at 15-digit precision has
   > `$r\approx20\gg1$` and is a false positive.
   Именно это утверждение задавало планку Stage 2, и в v2 оно сохранено.
4. **Число рестартов** — внутреннее расхождение статьи **сохраняется в v2**:
   «300» встречается пять раз (`N=300`, `300-restart` ×2, `all 300 restarts` ×2),
   «500» — два раза (`500 independent restarts`, `All 500`). Код авторов использует
   `N_RESTARTS = 500`.

**Вывод:** ни одна наша формулировка не опирается на устаревшую версию, и ничего из
отчётов не изымается.

---

# Stage 3 — дополнение к источникам

Обращения **2026-08-20**.

## S11 — база квантовых графов (Cabello, Danielsen, López-Tarrida, Portillo)

**Адрес из брифа мёртв.** `http://www.ii.uib.no/~larsed/quantum_graphs/` на 2026-08-20
отдаёт HTTP 404 (редирект на страницу ошибки Университета Бергена). Мертвы и
`https://www.ii.uib.no/~larsed/`, и `https://www.ii.uib.no/~larsed/quantum_graphs/`,
и предполагавшееся зеркало `https://larsed.github.io/quantum_graphs/`.

**Что удалось получить.** Индексная страница базы из Wayback Machine:
- снимок `20220119160620`, выгрузка `sources/cabello_db_index.html`,
  SHA-256 в `sources/cabello_db.sha256`;
- снимок `20240420000804`, выгрузка `sources/cabello_2024.html` — содержание идентично.

Дословно со страницы (формат столбцов):

> Data format (columns): id# nauty-string α ϑ α * d upper bound for orthogonal rank
> Q=(ϑ-α)/(intersection number) S=(α * -ϑ)/(intersection number) intersection number
> intersection number of the complement graph chromatic number of the complement graph

и таблица загрузок:

> n Download Size
> 5 quantum5 1 graph
> 6 quantum6 3 graphs
> 7 quantum7 33 graphs
> 8 quantum8 498 graphs
> 9 quantum9 16533 graphs (902KB)
> 10 quantum10 975330 graphs (5.1MB compressed)

**Ключевое обстоятельство, устанавливающее объём базы:** это список **не всех** графов,
а только тех, у которых ϑ > α. Страница называет их «quantum graphs», и счётчики
(1, 3, 33, 498, 16533, 975330) — это счётчики графов с положительным зазором, а не
общее число неизоморфных графов на n вершинах.

**Сами файлы данных недостижимы.** `quantum5`…`quantum10.bz2` в Wayback Machine никогда
не сохранялись: запрос CDX по `ii.uib.no/~larsed/quantum_graphs/*` возвращает снимки
**только** индексной страницы. Поиск зеркал результата не дал. Поэтому:

- **счётчики** — проверяемы и процитированы выше;
- **значения α, ϑ, α\* по каждому графу — UNVERIFIED и в сравнении не участвуют**;
- **пографовая сверка, которую требует бриф 3.a.3, невыполнима**, и это записано как
  факт, а не как пропуск.

Правило о недостижимом источнике применено буквально: то, что удалось прочитать,
процитировано; то, что не удалось, помечено и исключено из решающих сравнений.

## S12 — теоретическое основание отсева, найденное попутно

A. Cabello, L. E. Danielsen, A. J. López-Tarrida, J. R. Portillo,
*Basic exclusivity graphs in quantum correlations*, https://arxiv.org/abs/1211.5825 —
обращение 2026-08-20, выгрузка `sources/eprint_1211.5825`,
исходник `sources/ep1211/Fundamental_structures_17_afterpraproofs.tex`. Из аннотации:

> We prove that quantum theory only violates those NC inequalities whose exclusivity
> graphs contain, as induced subgraphs, odd cycles of length five or more, and/or their
> complements.

**Читается так:** Δ(G) > 0 влечёт наличие индуцированной нечётной дыры или антидыры
длины ≥ 5, то есть несовершенство G. Это ровно то направление, на котором стоит
звуковость нашего отсева F1 (совершенный ⇒ Δ = 0), и оно здесь получено независимо от
нас и раньше нас. **Обратное неверно**, и наши данные это показывают количественно:
на n = 8 несовершенных графов 3 312, а с Δ > 0 — только 498. Утверждение о
необходимости, не о достаточности.

---

## S7 — Knuth, «The Sandwich Theorem» (литчек Stage 7, выполнен ПОСЛЕ счёта)

D. E. Knuth, *The Sandwich Theorem*, Electronic Journal of Combinatorics **1** (1994),
#A1; препринт arXiv:math/9312214v1, 6 Dec 1993.
https://arxiv.org/abs/math/9312214 — обращение **2026-08-24**.
Выгрузка: `sources/knuth_sandwich_theorem.pdf` (49 страниц, 361 260 байт),
текст `sources/knuth_sandwich_theorem.txt`.

Порядок соблюдён по предрегистрации Stage 7 §7.d: блоки 7.a–7.c посчитаны и записаны
до того, как этот источник был открыт. Найденное ниже — **известное свойство,
применённое к новой задаче**, а не находка стадии.

### S7.1 — аддитивность ϑ на дизъюнктном объединении

`knuth_sandwich_theorem.txt` строки 973, 977:

> `18. The direct sum of graphs. Let G = G′ + G′′ be the graph on vertices`
>
> `ϑ(G, w) = ϑ(G′, w′) + ϑ(G′′, w′′) , (18.2)`

Строка 980: «`We can prove (18.2) by constructing orthogonal labelings (a, b)`» — далее
конструктивное доказательство, строки 980–1050.

### S7.2 — ϑ при соединении (join)

Строки 1052 и 1064:

> `19. The direct cosum of graphs. If G′ and G′′ are graphs on disjoint vertex sets V ′`
>
> `ϑ(G, w) = max ( ϑ(G′, w′), ϑ (G′′, w′′) )   (19.2)`

Строка 1055: «`This means u − −v in G if and only if either u − −v in G′ or u − −v in
G′′ or u and v belong to opposite vertex sets`» — то есть cosum есть соединение
(все перекрёстные пары смежны).

### S7.3 — что из этого следует для конструкции C_k

Конструкция C_k(G) из `PREREGISTRATION_STAGE7.md` §1 есть в точности

    C_k(G) = {v} cosum (G + K̄_{k−1}),

поэтому по (18.2) и (19.2)

    ϑ(C_k(G)) = max( ϑ({v}), ϑ(G) + ϑ(K̄_{k−1}) ) = max( 1, ϑ(G) + k − 1 )
              = ϑ(G) + k − 1,   так как ϑ(G) ≥ α(G) ≥ 1.

**Приоритет.** Обе формулы опубликованы Кнутом в 1993/1994 и восходят к Ловасу (1979);
новизны в них нет и мы её не заявляем. Новым в Stage 7 является только применение:
что верхние слои разложения по числу независимости целиком порождаются этим переносом,
и что граница наследования при n = 9 и n = 10 равна a\* = 5. Само неравенство H7
(D(n,a) ≥ T(n,a)) — прямое следствие S7.1 и S7.2, а не самостоятельный результат.

---

## S8 — Nie, Ranestad, Sturmfels: алгебраическая степень SDP (литчек Stage 7.1b, ПОСЛЕ формулировки)

J. Nie, K. Ranestad, B. Sturmfels, *The Algebraic Degree of Semidefinite Programming*,
Mathematical Programming **122** (2010) 379–405; препринт arXiv:math/0611562v3, 8 Sep 2008.
https://arxiv.org/abs/math/0611562 — обращение **2026-08-24**.
Выгрузка: `sources/nie_ranestad_sturmfels_sdp_degree.pdf` (23 страницы, 1 474 359 байт),
текст `sources/nie_ranestad_sturmfels_sdp_degree.txt`.

Порядок соблюдён: утверждение 7.1b.d об обрыве ряда замкнутых форм сформулировано и
закоммичено (`ae3ca4b`) прежде, чем этот источник был открыт.

### S8.1 — степень оптимума SDP и невыразимость в радикалах

Строки 98–103:

> `Our analysis shows that the algebraic degree of SDP equals six when m = 2 and n = 3.`
> `If the matrix B and the plane U are defined over Q then the coordinates of the optimal`
> `solution Ŷ are algebraic numbers of degree six. By Galois theory, the solution Ŷ cannot in`
> `general be expressed in terms of radicals. For any specific numerical instance we can use the`
> `command “galois” in maple to compute the Galois group, which is then typically found to`
> `be the symmetric group S6.`

### S8.2 — степень «обычно очень велика»

Строки 148–151:

> `The algebraic degree of semidefinite programming addresses the computational complexity`
> `at a fundamental level. To solve the semidefinite programming exactly essentially reduces`
> `to solve a class of univariate polynomial equations whose degrees are the algebraic degree.`
> `As we will see later in this paper, the algebraic degree is usually very big, even for some small`
> `problems.`

Строка 863 — конкретные значения при n = 6:

> `δ(6, 6, 4) = 1400 , δ (7, 6, 4) = 2040 , δ (8, 6, 4) = 2100 , δ (9, 6, 4) = 1470 .`

### S8.3 — что это подтверждает и чего не подтверждает

**Подтверждает** формулировку 7.1b.d: типичная алгебраическая степень оптимума SDP с
рациональными данными велика уже при матрицах 3×3 (шесть, с группой Галуа S₆ и без
выражения в радикалах) и исчисляется тысячами при 6×6. Ожидать замкнутых форм для
матриц 11×11 нет оснований; обрыв ряда на n = 11 — норма, а не неудача.

**Не подтверждает буквально**: результат относится к **типичной** (generic) SDP, а наша —
структурированная (ϑ), с нулями на рёбрах и следом 1, и потому не покрывается их
теоремами напрямую. Низкие степени при n ≤ 10 (от 1 до 4) — именно отклонение от
типичного, и объяснять их надо структурой и симметрией, а не общей теорией.

Наблюдение, записываемое как наблюдение и без пересчёта каких-либо корреляций:
|Aut| максимизаторов по ряду равен 10, 10, 14, 8, 12, 16 и **2** при n = 11. Граф,
на котором степень уходит за 48, — наименее симметричный из всех семи, то есть первый
в ряду, близкий к типичному в смысле S8.1–S8.2. Механизма отсюда не выводится.

---

## S9 — OEIS A001349, число связных графов (проверка счётов и оценки для n = 12)

*The On-Line Encyclopedia of Integer Sequences*, последовательность **A001349**,
«Number of simple connected graphs on n unlabeled nodes».
https://oeis.org/A001349 — обращение **2026-08-24**, выгрузка
`sources/oeis_A001349.json` (JSON, 16 633 байта).

| n | A001349 | наш счёт `geng -c -u n` |
|--:|---|---|
| 8 | 11 117 | 11 117 |
| 9 | 261 080 | 261 080 |
| 10 | 11 716 571 | 11 716 571 |
| 11 | 1 006 700 565 | 1 006 700 565 |
| 12 | **164 059 830 476** | не считалось |
| 13 | 50 335 907 869 219 | не считалось |

**Совпадение по всем четырём размерам, которые мы перебирали**, включая одиннадцать
вершин. Это независимая внешняя проверка полноты наших переборов — до сих пор она
опиралась только на согласие суммы по частям `res/mod` со счётом самого `geng`, то есть
на один и тот же инструмент с двух сторон.

Отсюда же берётся оценка стоимости n = 12, приводимая в `OPEN_PROBLEM.md`: наша
измеренная пропускная способность на семи процессах есть 1.402·10⁷ графов в час
(1 006 700 565 за 71.8 ч), значит 164 059 830 476 графов потребуют **≈ 11 700 часов,
то есть около 490 суток** на том же железе. Множитель между одиннадцатью и двенадцатью
вершинами — 163.

## S13 — литчек Stage 9 (выполнен ПОСЛЕ счёта, блок 9.d)

Порядок соблюдён: `PREREGISTRATION_STAGE9.md` запечатан коммитом `585a275`
(2026-08-26T11:40Z), все замеры 9.a закончены, и только после этого открыт поиск.
Дата обращения по всем пунктам ниже — **2026-08-26**.

### S13.1 — оговорка о типичности у Nie–Ranestad–Sturmfels

Тот же источник, что и §S8 (файл `sources/nie_ranestad_sturmfels_sdp_degree.pdf`,
md5 `14e0660d102011ddc228755c948c8c58`). Для Stage 9 решающей оказывается не таблица
степеней, а оговорка авторов о границах их результата. Строки 383–387:

> `This experiment highlights again the genericity hypothesis made throughout this paper.`
> `We shall always assume that the m-tuple (A1, ..., Am), the cost matrix C and vector b are`
> `generic. All results in this paper are only valid under this genericity hypothesis. Naturally,`
> `special phenomena will happen for special problem instances. For instance, the rank of the`
> `optimal matrix can be outside the Pataki interval. While such special instances are important`
> `for applications of SDP, we shall not address them in this present study.`

Таблица 2 (строка 863 того же файла) перепроверена независимо от §S8 прямым чтением
PDF: при n = 6 значения δ(6,6,4) = 1400, δ(7,6,4) = 2040, δ(8,6,4) = 2100,
δ(9,6,4) = 1470, а также δ(9,6,3) = 3812 — то есть диапазон «1400–2100» реален, но
не является верхней границей столбца. Степень 6 при S₆ относится к **m = 2, n = 3**,
где n — размер матрицы; это действительно матрицы 3×3.

**Что отсюда следует для Stage 9.** Наша SDP — не типичная: матрицы ограничений суть
0/1-шаблоны рёбер, след единичный. Авторы сами выводят такие задачи за рамки своих
теорем приведённой цитатой. Поэтому наши низкие степени **не противоречат** их
результату и не являются его опровержением; они лежат в области, которую их работа
явно не рассматривает. Всякая формулировка вида «наши степени на два-три порядка ниже
типичной» обязана нести эту оговорку рядом.

### S13.2 — мерил ли кто-нибудь алгебраическую степень ϑ

Поиск по запросам «algebraic degree Lovász theta function», «"algebraic degree"
"theta function" graph Lovász number minimal polynomial irrational», «Lovász theta
function rational values graph classes algebraic degree» (обращение 2026-08-26) не дал
ни одной работы, измеряющей алгебраическую степень ϑ по классу графов. Найденное
относится к вычислению значений (Sage, циркулянты, Paley), к характеризации ϑ через
производящие функции блужданий (arXiv:2501.15277), к оценкам на случайных графах.

**Формулируется как отрицательный результат поиска, а не как утверждение о литературе.**
Правило 0 не позволяет сказать «этого никто не делал»: отсутствие в доступных нам
источниках не есть отсутствие в литературе. Корректная запись: *в источниках,
достижимых нам на 2026-08-26, такого измерения не найдено.*

### S13.3 — известны ли классы графов с рациональным ϑ

Отдельные рациональные значения в литературе встречаются — например, числа Ловаса
графов Келлера включают 4, 6 и 28/3 (найдено поиском, самих работ мы не выгружали,
поэтому эти три числа помечаются `UNVERIFIED` и **не используются** ни в одном
сравнении). Характеризации классов с рациональным ϑ не найдено.

Наши собственные рациональные значения получены здесь и точны: ϑ = 11/3 у
максимизатора n = 9 и у трёх графов из первой пятёрки n = 10 (§S9 стадии 2), и
ϑ = α у всех графов с Δ = 0 по построению.

### S13.4 — степень SDP при наличии симметрии

Ожидание, записанное в `PREREGISTRATION_STAGE9.md` §9 до счёта, было: «это почти
наверняка существует». Поиск (запрос «symmetry reduction semidefinite programming
algebraic degree automorphism group lower degree», обращение 2026-08-26) находит
обширную классическую литературу по **редукции** SDP по симметрии — Gatermann–Parrilo,
де Клерк и соавторы, Schrijver, — где группа действует на матрицах задачи и размер
матриц падает до числа орбит. Это про **вычислительный** выигрыш.

Работы, связывающей **алгебраическую степень оптимума** с порядком группы
автоморфизмов, найти не удалось. Встреченный в выдаче термин «singularity degree
остаётся тем же после редукции по симметрии» относится к другому понятию (степень
сингулярности в смысле facial reduction) и **не** является ответом на наш вопрос;
смешивать их нельзя.

**Как это ложится на исход 9.b.** Гипотеза H9-C (степень определяется симметрией)
опровергнута нашими данными: |ρ| < 0.20 на трёх размерах из четырёх, знаки не
согласованы. Литчек не даёт основания считать, что мы опровергли нечто установленное:
такой связи в найденных источниках не утверждается. То есть наш вклад здесь —
**измерение на конкретном классе**, а не опровержение известной теоремы и не открытие
новой связи. Записано ровно так, как требовал §9 предрегистрации, и исход этого
не меняет.

---

## S14 — база квантовых графов НАЙДЕНА; §S11 отменяется в части недоступности

**§S11 не правится.** Он верно описывает состояние на 2026-08-20: адрес мёртв, данные не
архивированы, пографовая сверка невыполнима. Ниже — что изменилось.

**Письмо.** 2026-08-26 отправлен запрос Ларсу Эйрику Даниэльсену на `larsed@gmail.com`
(адрес взят с его собственной страницы `codetables.de/larsed/`, а не по памяти).
**2026-08-27 07:33 UTC получен ответ:**

> Hi,
>
> Does this page have the data you need?: https://codetables.de/larsed/quantum_graphs/
>
> --Lars Eirik

**Выгрузка, обращение 2026-08-27.** `sources/quantum_graphs/`, контрольные суммы в
`sources/quantum_graphs.sha256`:

| файл | байт | sha256 (первые 16) |
|---|--:|---|
| `index.html` | 1 671 | `ab66b2750a6577b7` |
| `quantum5` | 48 | `07c6c1a58e50e9a3` |
| `quantum6` | 147 | `c59bf9585a711082` |
| `quantum7` | 1 680 | `c1365f7913aab1c4` |
| `quantum8` | 26 424 | `0af9d78dd1e00c5f` |
| `quantum9` | 923 399 | `428d95d7f3246 7b8` |
| `quantum10.bz2` | 5 251 409 | `2aa82b149103dd5c` |

Строк: 1, 3, 33, 498, 16 533, 975 330 — ровно счётчики индексной страницы, процитированные
в §S11 по архивному снимку. Индексная страница на codetables совпадает по содержанию с
архивным снимком 2022 года.

Формат колонок (с самой страницы): `id# / nauty-string / α / ϑ / α* / d / upper bound for
orthogonal rank / Q / S / intersection number / intersection number of the complement graph
/ chromatic number of the complement graph`.

### S14.1 — пографовая сверка, которая в стадии 3 была объявлена невыполнимой

`runners/run_db_compare.py` → `results/report_db_compare.json`. Два независимых перебора
с разрывом в четырнадцать лет, сопоставленные **поимённо**, а не по счётчикам:

| n | база | наших (τ = 10⁻⁶) | только у них | только у нас | расхождений α | макс \|Δϑ\| |
|--:|--:|--:|--:|--:|--:|--:|
| 5 | 1 | 1 | 0 | 0 | 0 | 3.2·10⁻⁵ |
| 6 | 3 | 3 | 0 | 0 | 0 | 3.2·10⁻⁵ |
| 7 | 33 | 33 | 0 | 0 | 0 | 4.2·10⁻⁵ |
| 8 | 498 | 498 | 0 | 0 | 0 | 4.8·10⁻⁵ |
| 9 | 16 533 | 16 533 | 0 | 0 | 0 | 1.3·10⁻⁴ |
| 10 | 975 330 | 975 338 | **0** | **8** | 0 | 5.3·10⁻⁵ |

**Разметка graph6 совпадает без единого исключения**: каждый код базы найден у нас как
строка, без изоморфных сверок. Расхождений по числу независимости — **ноль на 992 398
графах**. Расхождения по ϑ во всех случаях укладываются в четыре печатаемых знака базы.

**При τ = 10⁻⁷ у нас появляются лишние графы на n = 8 и 9** — 2 и 67 штук. Все они
закрыты сэндвичем: χ(Ḡ) = α, то есть Δ = 0 **доказано**, а наши 1.0–1.3·10⁻⁷ есть шум
солвера. База права, мы правы, порог 10⁻⁶ — правильный.

### S14.2 — восемь графов при n = 10: гипотеза о пороге ОПРОВЕРГНУТА

Расхождение в восемь графов не объясняется порогом. Их зазоры лежат от 2.7·10⁻³ до
8.3·10⁻³ — на три порядка выше шума, — и **ни один не закрывается сэндвичем**: χ(Ḡ)
строго больше α у всех восьми.

Каждому построен **точный примальный сертификат** (`runners/certify_db_extras.py` →
`results/report_db_extras_certified.json`): рациональная матрица X, симметричная, со следом
1, с нулями на всех рёбрах, PSD по двум независимым методам, и 1ᵀX1 > α. Отсюда ϑ ≥ 1ᵀX1 > α
в точной рациональной арифметике:

| graph6 | α | доказано 1ᵀX1 ≥ | доказанный зазор ≥ |
|---|--:|---|---|
| `I?\`e\`qqUo` | 4 | 4.002735945 | 2.736·10⁻³ |
| `I?\`e\`qsZO` | 4 | 4.003703963 | 3.704·10⁻³ |
| `I?\`e\`qskg` | 4 | 4.008309934 | 8.310·10⁻³ |
| `I?\`edd[FW` | 4 | 4.007417926 | 7.418·10⁻³ |
| `I?bebOxNG` | 4 | 4.003371966 | 3.372·10⁻³ |
| `ICQe\`pcMg` | 4 | 4.006417923 | 6.418·10⁻³ |
| `ICQe\`psMg` | 4 | 4.006361924 | 6.362·10⁻³ |
| `ICvdq~sNo` | 3 | 3.002891971 | 2.892·10⁻³ |

**Вывод, сформулированный осторожно.** Восемь графов имеют ϑ > α, и это доказано. Их нет в
базе. Почему — мы не знаем и не утверждаем: причина может лежать в их перечислении, в их
фильтре, в порче файла за четырнадцать лет или в чём-то ещё, чего мы не видим. Мы
устанавливаем факт расхождения и сторону, на которой лежит доказательство, и не
приписываем причину.

---

## S15 — ревизия прав на выгрузки, 2026-08-27

Проверено по каждому файлу в `sources/`, какая лицензия объявлена и допускает ли она
хранение копии в **публичном** репозитории. Часть выгрузок изъята. **Правило 0 от этого
не страдает:** цитаты с номерами строк выше и SHA-256 ниже вместе доказывают, что
источник был прочитан именно в этом виде, и позволяют любому получить тот же файл и
проверить те же строки — не требуя, чтобы мы его перераспространяли.

### S15.1 — изъято: arXiv, лицензии без права повторного распространения

Формулировка самого arXiv про `arXiv.org perpetual, non-exclusive license 1.0`
(https://info.arxiv.org/help/license/index.html, обращение 2026-08-27):

> This license gives limited rights to arXiv to distribute the article, and also limits
> re-use of any type from other entities or individuals.

| файл | работа | лицензия на abs-странице | SHA-256 |
|---|---|---|---|
| `nie_ranestad_sturmfels_sdp_degree.pdf` | arXiv:math/0611562 | `nonexclusive-distrib/1.0` | `4be08961ee399eed9543fab10a0616418469f63e170dd493bf8af981c064293f` |
| `nie_ranestad_sturmfels_sdp_degree.txt` | извлечение из него | — | `cf3fe2ff500cf63562203eec0832156017e201f16fef61f945b1781a24105734` |
| `knuth_sandwich_theorem.pdf` | arXiv:math/9312214 | `assumed-1991-2003` | `b0ac4c3f6431641a2ff8a3e614c71cfb5038c4654109f7aa04fd6a29272c99fa` |
| `knuth_sandwich_theorem.txt` | извлечение из него | — | `2559019eeb7feb27c57dd16c17b1b1a77a6c97901fb31bfd1880a19d97f3dcd0` |
| `eprint_1211.5825` | arXiv:1211.5825 | `nonexclusive-distrib/1.0` | `2a80e5cfd8754536426e2d1293043a6415cac500b8976a0f4657e11fd7e247e5` |
| `ep1211/Fundamental_structures_17_afterpraproofs.tex` | то же | — | `d82c41ed5609b2006c68206b3cca1b52c2f27fffb47e1d772e6a1fe9642a9b7c` |
| `ep1211/Fig0.eps` | то же | — | `10447d941e4a0725f374578eb206279a3e42dd4775b2ee930dcb4f9bae4b69bc` |
| `ep1211/Fig1.eps` | то же | — | `e3371cf052e5362ce53c6569a035f3c7875815dd5aa0483ceef7cab548046619` |

**Все процитированные выше строки остаются проверяемыми:** скачать по указанному arXiv-ID,
сверить SHA-256, открыть названную строку.

### S15.2 — изъято: не цитируется вовсе

`letchford_giandomenico_rossi_theta_survey.pdf`
(`997d5d96e3fcb45ad9326124b625fe1825f3c9e839dec186d89e57731214083a`) и
`letchford_theta_survey.txt`
(`186e2848aa97f01db3a6f93fcae81893d047f486c3d659b85c9b16b0bd026e1b`) не цитируются ни в
одном отчёте и ни в одном документе кампании. Выгрузка была сделана и не пригодилась;
держать чужой обзор без надобности незачем.

### S15.3 — изъято: копия чужого кода без лицензии

`sources/quadc5_authors_repo/` — клон https://github.com/ugurtamerphys/quad-c5-contextuality
(§S2). У репозитория **не объявлено лицензии** (`gh api ... --jq .license` → `null`,
обращение 2026-08-27), то есть по умолчанию все права защищены.

**Содержательной потери нет.** Их же архив на Zenodo,
DOI 10.5281/zenodo.20465134, объявлен **CC BY 4.0** (`sources/zenodo_20465134.json`,
поле `license: {"id": "cc-by-4.0"}`), и §S2.1 фиксирует, что архив **побайтово совпадает**
с клоном. Остаётся лицензированная копия `sources/zenodo_extract/`, с атрибуцией.
Проверка `diff -rq` двух каталогов на 2026-08-27: расхождений нет.

### S15.4 — изъято: база квантовых графов, заявления о правах нет

`sources/quantum_graphs/` (§S14). На странице `codetables.de/larsed/quantum_graphs/`
нет ни лицензии, ни заявления о правах, поэтому копия не перераспространяется.
Контрольные суммы всех семи файлов остаются в `sources/quantum_graphs.sha256`, а
`runners/run_db_compare.py` скачивает их сам и **сверяет с этими суммами**, отказываясь
работать при расхождении. Читатель получает те же байты, что использовали мы, не получая
их от нас.

Предложение задепонировать базу на Zenodo под именем Даниэльсена и авторов 2012 года
отправлено 2026-08-27 и ждёт ответа; если оно будет принято, у базы появится DOI и
архивная копия, и вопрос закроется по существу, а не обходом.

### S15.5 — оставлено, с указанием условий

| источник | условия | основание |
|---|---|---|
| arXiv:2605.12828 и его LaTeX | **CC BY 4.0** | указано на abs-странице, выгрузка `sources/arxiv_2605.12828_abs.html` |
| архив авторов на Zenodo | **CC BY 4.0** | `sources/zenodo_20465134.json` |
| nauty 2.9.3 | **Apache 2.0** | `COPYRIGHT` и `LICENSE-2.0.txt` внутри тарбола |
| базы графов Маккея | ограничений на странице не заявлено; файлы читаются раннерами 0.a, 0.c, 1.a | https://users.cecs.anu.edu.au/~bdm/data/ |
| OEIS A001349 | **CC BY-SA 4.0** | их EULA, п. 2, обращение 2026-08-27 |

---

### S15.6 — цитаты, которые жили только в изъятых дампах

Ниже дословно перенесено то, на что опираются документы кампании и что до ревизии
хранилось лишь внутри удалённых файлов. Теперь оно здесь, с номерами строк, и остаётся
проверяемым по SHA-256 из §S15.1.

**Библиографическая ссылка на Ловаса**, `knuth_sandwich_theorem.txt`, запись [12]:

> `[12] L. Lov´ asz, “On the Shannon capacity of a graph,” IEEE Transactions on Information`
> `Theory IT–25 (1979), 1–7.`

Отсюда берётся цитирование Ловаса 1979 — из библиографии Кнута, а не по памяти.

**Индексная страница базы квантовых графов**, `quantum_graphs/index.html`, описание
формата (уже процитировано в §S14, повторено здесь ради самодостаточности пункта):

> `id# nauty-string α ϑ α * d upper bound for orthogonal rank`

Слово `nauty-string` — основание утверждения, что разметка базы получена
инструментом Маккея, а значит совпадение с нашими кодами проверяет **вычисление, а не
перечисление**: общий пропуск был бы невидим обеим сторонам.

### S15.7 — почему история НЕ переписывается, и что вместо этого

Изъятие из индекса сделано. Изъятие **из истории** рассмотрено и отклонено, и вот на
каких основаниях — все проверены, а не приняты.

1. **Копия кода авторов вошла коммитом `dc07d1f` — тем самым, которым запечатана
   предрегистрация стадии 0.** Чистка потребовала бы переписать 104 коммита из 105 и
   сменить SHA у всех четырёх тегов.
2. **Это разорвало бы цепочку печатей.** `scripts/verify_seals.sh` проверяет печати
   против коммитов, названных по SHA; `dc07d1f` назван и в `REPORT.md`, и в самой
   `PREREGISTRATION.md`. Переписывание сменило бы эти SHA и обесценило бы ровно то
   доказательство порядка «предсказание раньше данных», на котором стоит вся кампания.
3. **И всё равно не достигло бы цели.** Архивы на Zenodo — снимки, они неизменяемы: в
   `contextuality-gap-exhaustive-v2.2.zip` изъятые файлы присутствуют (22 записи), и то
   же верно для v1.0.0, v2.0 и v2.1. Переписывание истории на GitHub их оттуда не убрало
   бы.

Обмен получился бы такой: полная потеря аудиторского следа предрегистраций ради
**частичного** устранения копий, которые остаются в четырёх архивах с DOI. Это плохой
обмен, и он не делается.

**Что сделано вместо.** Копии убраны из текущего дерева и из будущих архивов; каждая
названа здесь с лицензией, SHA-256 и способом получить тот же файл у правообладателя;
раннер сверки скачивает базу сам и проверяет суммы. Если правообладатель попросит,
переписывание истории остаётся доступным действием — но тогда это будет осознанная плата
за конкретное требование, а не превентивная порча собственного доказательства.

---

## S16 — библиографические записи CSW и Amselem (заведены при сборке списка литературы)

Обе работы цитируются в статье A с полными выходными данными (§1.1 «Where the quantity
comes from» и §1.2 «What was known»), но собственного пункта здесь до сих пор не имели:
данные брались напрямую из выгрузки `sources/eprint_2605.12828/paper.tex` — обращение
**2026-08-19**, повторно сверено побайтово 2026-08-20 (§S10). Пункт заведён, чтобы ни одна
позиция списка литературы не опиралась на память.

**Cabello — Severini — Winter**, `paper.tex` строки 1478–1482:

> `\bibitem{Cabello2014}`
> `A.~Cabello, S.~Severini, and A.~Winter,`
> `\emph{Graph-theoretic approach to quantum correlations},`
> `Phys.\ Rev.\ Lett.\ \textbf{112}, 040401 (2014),`
> `\doi{10.1103/PhysRevLett.112.040401}.`

**Amselem — Danielsen — López-Tarrida — Portillo — Bourennane — Cabello**, `paper.tex`
строки 1490–1495:

> `\bibitem{Amselem2012}`
> `E.~Amselem, L.~E.~Danielsen, A.~J.~L\'{o}pez-Tarrida, J.~R.~Portillo,`
> `M.~Bourennane, and A.~Cabello,`
> `\emph{Experimental fully contextual correlations},`
> `Phys.\ Rev.\ Lett.\ \textbf{108}, 200405 (2012),`
> `\doi{10.1103/PhysRevLett.108.200405}.`

Оттуда же — запись Ловаса, `paper.tex` строки 1484–1488, нужная ради DOI:

> `\bibitem{Lovasz1979}`
> `L.~Lov\'{a}sz,`
> `\emph{On the Shannon capacity of a graph},`
> `IEEE Trans.\ Inf.\ Theory \textbf{25}, 1 (1979),`
> `\doi{10.1109/TIT.1979.1055985}.`

**Расхождение, записанное, а не сглаженное.** Авторы печатают том Ловаса как
`\textbf{25}`, Кнут в своей библиографии (§S15.6, строка 2613 выгрузки) — как `IT–25`,
и с диапазоном страниц `1–7`. Список литературы статьи A следует Кнуту, потому что
именно оттуда цитирование Ловаса и было взято в §1.1; DOI берётся отсюда.

**Ловушка, установленная при этой сверке, — ложный ноль у `grep`.**
`sources/knuth_sandwich_theorem.txt` содержит нулевые байты (`file` называет его `data`),
поэтому обычный `grep` по нему молча возвращает **ноль** совпадений: строка 2613 со
ссылкой [12] не находится ни по «Shannon», ни по «capacity» — только с ключом `-a`. Это
тот же класс ложного нуля, что и жёсткая вёрстка абзацев, записанная в `CLAUDE.md`.
**По выгрузкам в `sources/` — всегда `grep -a`.**

## S17 — сведения об архиве авторов на Zenodo, взятые из самой записи

`sources/zenodo_20465134.json`, обращение **2026-08-19** (та же выгрузка, что в §S2.1):

> `"creators": [{"name": "ugurtamerphys", "affiliation": null}]`,
> `"title": "ugurtamerphys/quad-c5-contextuality: First release"`,
> `"publication_date": "2026-05-30"`, `"doi": "10.5281/zenodo.20465134"`.

**Поле `creators` содержит имя пользователя GitHub, а не имя человека.** В списке
литературы позиция приводится ровно так, как её объявляет запись; раскрывать
`ugurtamerphys` в «U. Tamer» значило бы делать вывод, а не цитировать, — и здесь это
не делается.

## S18 — точное имя последовательности OEIS

`sources/oeis_A001349.json`, обращение **2026-08-24** (§S9), поля `number` и `name`:

> `"number": 1349`, `"name": "Number of simple connected graphs on n unlabeled nodes."`

## S19 — McKay–Piperno, «Practical graph isomorphism, II» (заведено при доработке списка)

nauty в этой работе — инструмент перечисления, и комбинаторный рецензент ждёт обычную
ссылку на статью, а не только на дистрибутив (§S5). Позиция заводится по правилу 0: сначала
выгрузка, потом пункт здесь, потом строка в списке. **Ни одно поле не взято из памяти.**

### S19.1 — что говорит сам дистрибутив (основной источник, уже в репозитории)

Руководство `nug29.pdf` лежит внутри `sources/nauty2_9_3.tar.gz` (SHA-256 тарбола — в §S5).
Извлечение текста: `sources/nauty_nug29.txt`, SHA-256
`e4c808c09b150e629fa2920af361f28a874818a1fe95287c88d227f016955447`, обращение **2026-09-07**.

Строка 5475 — просьба авторов о цитировании:

> `If you use nauty or Traces in your published research, please cite our paper [10].`

Строки 8945 и 8947 — сама позиция [10] из списка литературы руководства:

> `[10] B. D. McKay and Adolfo Piperno, Practical graph isomorphism II, J. Symbolic Com-`
> `put., 60 (2014) 94–112. Available at https://arxiv.org/abs/1301.1493.`

**Права.** `COPYRIGHT` внутри тарбола относит все файлы, не перечисленные в категориях B–G,
к категории A (copyright Brendan McKay) и лицензирует пакет под **Apache License 2.0**;
`nug29.pdf` в B–G не перечислен. Поэтому извлечение хранится здесь наравне с тарболом.
Это то же основание, что записано в §S15.5.

### S19.2 — зарегистрированная запись издателя (DOI, точное написание заглавия)

`sources/crossref_jsc_2013_09_003.json`, обращение **2026-09-07**, SHA-256
`b34b8903e699d31dee713a2f90238b5ac96de59e7ecd24f9b12fcf366467d1e9`. Поля записи:

> `"DOI": "10.1016/j.jsc.2013.09.003"`, `"title": ["Practical graph isomorphism, II"]`,
> `"container-title": ["Journal of Symbolic Computation"]`, `"volume": "60"`,
> `"page": "94-112"`, `"published-print": {"date-parts": [[2014, 1]]}`,
> `"author": [{"given": "Brendan D.", "family": "McKay"}, {"given": "Adolfo", "family": "Piperno"}]`

### S19.3 — препринт

`sources/arxiv_1301.1493_abs.html`, обращение **2026-09-07**, SHA-256
`e69fb116f127d86a93285e435fdae8af593209fec7cf91a48d2f4ec80f9142af`. Заглавие
`Practical graph isomorphism, II`, авторы `Brendan D. McKay, Adolfo Piperno`, подано
8 января 2013. Блок `Cite as:` страницы даёт идентификатор в той форме, в какой он
печатается в списке:

> `Cite as: arXiv:1301.1493 [cs.DM]`

 Поля `Journal ref.` и `DOI` на abs-странице **отсутствуют** — том и
страницы берутся поэтому из §S19.1 и §S19.2, а не отсюда.

### S19.4 — расхождения между четырьмя записями, записаны, а не сглажены

Четыре источника дают три разных написания заглавия и два разных года. Ни одно не
поправлено молча.

| источник | заглавие | год |
|---|---|---|
| руководство `nug29.pdf`, §S19.1 | `Practical graph isomorphism II` | 2014 |
| страница nauty, §S19.6 | `Practical Graph Isomorphism, II` | **2013** |
| Crossref, §S19.2 | `Practical graph isomorphism, II` | 2014 |
| arXiv, §S19.3 | `Practical graph isomorphism, II` | препринт 2013 |

Список следует **Crossref**: `Practical graph isomorphism, II`, 2014. Заглавие — потому что
это форма, зарегистрированная за DOI; год — потому что `published-print` в записи издателя
стоит `[[2014, 1]]`, то есть номер тома вышел в январе 2014, а `2013` на странице nauty —
год онлайн-публикации. Обе даты верны о разных событиях, и выбирать между ними по памяти
было бы ровно тем, чего правило 0 не разрешает. Тот же класс расхождения, что у Ловаса в
§S16 (`IT–25` против `25`).

### S19.5 — что НЕ перераспространяется

`sources/arxiv_1301.1493_abs.html` и `sources/crossref_jsc_2013_09_003.json` **в репозиторий
не кладутся** и внесены в `.gitignore`. Причина для первого — arXiv объявляет для
1301.1493 лицензию `http://arxiv.org/licenses/nonexclusive-distrib/1.0/`, то есть
неисключительное право распространения, выданное arXiv, а не третьим лицам; это то же
основание, по которому дампы изымались в §S15.1. Для второго — условия повторного
распространения метаданных нами не выяснялись, и предполагать их мы не будем.

Обе выгрузки остаются проверяемыми по SHA-256 выше: любой может скачать их заново по
адресам `https://arxiv.org/abs/1301.1493` и
`https://api.crossref.org/works/10.1016/j.jsc.2013.09.003` и сверить хеш. Несущие поля
позиции — авторы, заглавие, журнал, том, год, страницы — целиком покрыты §S19.1, которая
лежит в репозитории.

### S19.6 — страница nauty: просьба авторов о цитировании, выгрузка от 2026-08-19

`sources/probe_nauty.html`, SHA-256
`06f0910301252a026d51807d4473bdca34e9ecedd917efd6ba23adac83d5f379`, обращение
**2026-08-19** — та же выгрузка, по которой в §S5 брался тарбол. Строки 64 и 67–71, дословно,
вместе с разметкой:

> `64: <h4>How to cite <b>nauty</b> or <b>Traces</b></h4>`
> `67:  If you use <b>nauty</b> or <b>Traces</b> in your research, please`
> `68:  cite this paper:<br/>`
> `69:  <tt>B. D. McKay and A. Piperno, Practical Graph Isomorphism, II,`
> `70:  <i>J. Symbolic Computation</i> (2013) <b>60</b> 94-112.`
> `71:  <a href="https://doi.org/10.1016/j.jsc.2013.09.003">…</a></tt>.`

**Это надо назвать прямо: материал лежал на диске с самого начала.** Формулировка
предыдущего захода — «обычной ссылки на nauty в `SOURCES.md` нет, вписать её означало бы
взять позицию из памяти» — была верна о `SOURCES.md` и неверна о `sources/`: выгрузка
существовала с 2026-08-19, и достаточно было в неё заглянуть. Позиция не была бы взята из
памяти уже тогда. Причина, по которой её не увидели, — поиск шёл по `SOURCES.md`, а не по
дампам, то есть по указателю вместо материала.

Файл под `sources/probe_*` и потому в `.gitignore` (строка 29); он не перераспространяется,
и несущие поля позиции целиком покрыты §S19.1, которая в репозитории лежит.

## S20 — архивная запись базы квантовых графов на Zenodo (заведена при депонировании, 2026-09-09)

База, найденная в §S14, до 2026-09-09 существовала одним файловым каталогом на одном
сервере, без лицензии и без постоянного идентификатора; §S15.4 поэтому запретил её
перераспространение и оставил в репозитории только контрольные суммы. 2026-09-09 файлы
депонированы на Zenodo — с согласия Л. Э. Даниэльсена, под выбранной им лицензией
CC BY 4.0, байт в байт, депозитор указан контрибутором в роли Data curator и автором данных
не является. Позиция заводится по правилу 0: сначала выгрузка, потом пункт здесь, потом
строка в списке литературы.

`sources/zenodo_22644982.json` — `GET https://zenodo.org/api/records/22644982`,
обращение **2026-09-09**, HTTP 200. Поля из самой записи:

> `"doi": "10.5281/zenodo.22644982"`, `"title": "Database of Quantum Graphs"`,
> `"publication_date": "2012"`, `"license": {"id": "cc-by-4.0"}`,
> `"created": "2026-09-09T13:54:59.148100+00:00"`.

Авторы записи — шестеро авторов статьи PRL 108, 200405 (2012) в порядке статьи:
Amselem, Elias; Danielsen, Lars Eirik; López-Tarrida, Antonio J.; Portillo, José R.;
Bourennane, Mohamed; Cabello, Adán. Порядок задан не нами: письмо Даниэльсена
2026-09-07 12:41 UTC — «Use the authors of the 2012 paper, in the same order as in the
paper». Лицензию выбрал он же тем же письмом — «CC BY 4.0 is fine for me».

ORCID проставлены только там, где подтверждение однозначно: три — потому что сами записи
ORCID заявляют DOI статьи; Даниэльсена (`0000-0002-5141-0531`) — потому что он подтвердил
его письмом 2026-09-09 07:53 UTC («Yes ORCID 0000-0002-5141-0531 is mine»). У Amselem и
Bourennane поля **пустые**: кандидаты по совпадению имени есть, подтверждений нет.

**Что это меняет и чего не меняет.** Файлы в записи побайтово те же, что проверялись в
§S14: шесть файлов скачаны обратно уже с опубликованной записи и сверены с
`sources/quantum_graphs.sha256` — шесть `OK`, код возврата 0. Запрет §S15.4 на
перераспространение **остаётся в силе для этого репозитория**: страница-источник
`codetables.de` по-прежнему без правового заявления, и раннеры по-прежнему скачивают
файлы оттуда и сверяют их с суммами. Появилось другое — у базы теперь есть citable-копия с
лицензией, и цитируется она DOI, а не URL.

Отчёты: `ZENODO_QUANTUM_GRAPHS_DEPOSIT_2026-09-07.md`,
`ZENODO_QUANTUM_GRAPHS_PUBLISHED_2026-09-09.md`.

## S21 — Instructions for Authors журнала Experimental Mathematics (заведено при подготовке подачи)

Страница закрыта проверкой Cloudflare (`HTTP/2 403`, `cf-mitigated: challenge`, тело
«Just a moment...» — выгрузка ответа в `sources/tandf_2026-09-09/uexm20_instructions_403_cloudflare.html`),
и ни одного успешного снимка её нет в Wayback. Текст **открыт браузером автором** и положен
в дерево.

`sources/uexm20_instructions_2026-09-09.txt` — 157 строк, 20 490 байт,
SHA-256 `1ab69af94cfa1edcc42143b6e39e30e873cff155610ad706bda18d98db360369`,
адрес `https://www.tandfonline.com/action/authorSubmission?show=instructions&journalCode=uexm20`,
обращение **2026-09-09**.

**Самодатировка документа — строка 157: `Updated 11-11-2021`.** Это существенно для чтения
всего остального: часть формулировок ниже — общий шаблон T&F пятилетней давности, а не
решение редакции о данной статье (яснее всего в строке 51, предписывающей «materials and
methods, results, discussion» математическому журналу).

### S21.1 — тип статьи, язык, рецензирование

Строка 33:

> Experimental Mathematics accepts the following types of article: research articles.

Строка 31:

> Please note that this journal only publishes manuscripts in English.

Строка 47:

> Once your paper has been assessed for suitability by the editor, it will then be
> **single blind** peer reviewed by independent, anonymous expert referees. If you have
> shared an earlier version of your Author's Original Manuscript on a preprint server,
> please be aware that anonymity cannot be guaranteed.

Отсюда: анонимная версия рукописи не требуется.

### S21.2 — порядок разделов

Строка 51:

> Your paper should be compiled in the following order: title page; abstract; keywords;
> main text introduction, materials and methods, results, discussion; acknowledgments;
> **declaration of interest statement**; references; appendices (as appropriate);
> **table(s) with caption(s) (on individual pages)**; figures; figure captions (as a list).

### S21.3 — объём, написание, кавычки, формат

Строка 54:

> Please include a word count for your paper. There are no word limits for papers in this
> journal.

Строка 68:

> Please use American spelling style consistently throughout your manuscript.

Строка 70:

> Please use double quotation marks, except where “a quotation is ‘within’ a quotation”.
> Please note that long quotations should be indented without quotation marks.

Строка 73:

> Papers must be submitted in LaTeX format.

Строка 102 (в разделе Checklist):

> Should contain an unstructured abstract of **150 words**.

### S21.4 — требования к исходнику LaTeX (раздел After Acceptance, строки 78–89)

> 78: Please be sure to use LaTex article style.
> 79: DO NOT hard code any elements that are handled automatically by Tex such as theorems,
>     lemmas, figures, tables, references, etc.
> 81: Be sure to include any auxiliary files necessary for running the paper (style files,
>     even if you consider them standard; nonstandard macro packages; .bib or .bbl files if
>     using bibtex; .eps figures; and so on).
> 82: Be as consistent as possible in using your own macros. Put them into a file that is
>     input at the top the document, after all style files. Do not embed any new definitions
>     in your text. Avoid redefining existing LaTeX commands.
> 84: Don't use two-column format.
> 85: Avoid using explicit vertical spacing commands such as vskip, medskip, bigbreak.
> 86: Likewise, avoid using explicit horizontal spacing commands.
> 87: DO NOT, under any circumstances, insert forced line breaks or page breaks in your
>     document.

Строка 76 задаёт вес этим пунктам:

> If any of these instructions are not followed, we will return the paper to you.

### S21.5 — что требуется в Checklist

> 100: All authors of a manuscript should include their full name and affiliation on the
>      cover page of the manuscript. … One author will need to be identified as the
>      corresponding author, with their email address normally displayed in the article PDF.
> 101: CRediT Roles. This journal supports the use of CRediT … Submitting authors should be
>      prepared to submit CRediT roles for themselves and their co-authors (where applicable)
>      as part of the submission process.
> 105: If no funding was obtained for the reported work, please declare that no funding was
>      obtained.
> 106: If there are no relevant competing interests to declare please state this within the
>      article, for example: The authors report there are no competing interests to declare.
> 107: Declaration of generative AI use. Please include a statement disclosing whether and
>      how generative AI has been used in the research and manuscript preparation process.
> 108: Data availability statement. … Where applicable, this should include the hyperlink,
>      DOI or other persistent identifier associated with the data set(s).
> 113: Tables. Tables should present new information rather than duplicating what is in the
>      text. Readers should be able to interpret the table without reference to the text.

### S21.6 — подача

Строка 120:

> This journal uses **ScholarOne Manuscripts** to manage the peer-review process.

Строка 122:

> If you are submitting in LaTeX, please convert the files to PDF beforehand. The PDF should
> be uploaded as the “Manuscript - with author details”/”Manuscript - anonymous” file. You
> will also need to upload your LaTeX source files, which should be uploaded as a single zip
> file alongside your submission and marked as “LaTeX Source Files”.

Строка 129:

> This journal applies the Taylor & Francis **Basic** Data Sharing Policy.

Строка 140:

> There are no submission fees, publication fees or page charges for this journal.

**Отменяет** утверждение о системе подачи, взятое из архивного снимка страницы журнала от
2026-05-03 («submission is online via the Submission Portal»,
`sources/tandf_2026-09-09/uexm20_about_this_journal_wayback_20260503.txt`, строки 97–98).
Права IFA: **ScholarOne**. Снимок 2024-10-07 того же адреса говорил то же, что IFA, — то
есть более свежий снимок был дальше от истины, чем более старый.

## S22 — требования AMS и Mathematics of Computation (заведено при подготовке редакции под Math. Comp.)

Раздел заведён 2026-09-25 под `PROMPT_QUADC5_mathcomp_edition.md`. **Редакция готовится
впрок и не подаётся, пока идёт рассмотрение в Experimental Mathematics**; требования нужны
до правки текста, а не после.

### S22.0 — что закрыто для машины, и что из этого следует

Домен `ams.org` целиком за проверкой Cloudflare. Три адреса отданы с `403` и телом
«Just a moment...», ответы сохранены как улика:

- `sources/ams_2026-09-25/mcom_submit_403.html` (5 398 байт) —
  `https://www.ams.org/mcom/mcomsubmit.html`;
- `sources/ams_2026-09-25/mcom_journal_403.html` (5 332 байта) — `https://www.ams.org/mcom/`;
- `sources/ams_2026-09-25/journal_authors_403.html` (5 494 байта) —
  `https://www.ams.org/publications/authors/journals/journal-authors`.

Обращение **2026-09-25**. Повтор с полным набором браузерных заголовков
(`User-Agent` Chrome 140, `Accept`, `Accept-Language`, `Sec-Fetch-Mode: navigate`) даёт тот
же `403`; `WebFetch` — тоже `403`. Wayback: у `mcomsubmit.html` 57 снимков, **последний от
2010-03-09** — шестнадцатилетний документ, для требований журнала негоден; у `/mcom/` и у
`journal-authors` успешных снимков нет вовсе.

**Поэтому помечено `UNVERIFIED` и не входит ни в одно решающее сравнение:**

1. **Собственные инструкции Mathematics of Computation** — в том числе всё, что журнал
   говорит о вычислительных и машинно-проверенных работах. Ни подтвердить, ни опровергнуть
   по выгрузкам нельзя.
2. **Ограничение «не более трёх подач за любые 12 месяцев»** — в выгрузках такого текста
   нет. Найдено поисковым индексом на странице «About Mathematics of Computation», и там же
   — тип рецензирования и право на desk-reject: см. **S22.5**. Это опора слабее выгрузки, и
   помечена как таковая. Заодно уточнение: по этому источнику лимит относится к подачам
   **в Mathematics of Computation**, а не «в журналы AMS», как сказано в брифе.
3. **Политика AMS о раскрытии генеративного ИИ** — дословной формулировки найти не
   удалось. Поиск по `ams.org` возвращает только Ad Hoc Committee on AI and the
   Mathematical Community (учреждён президентом AMS 2023-07-10) и статью в Notices
   (`https://www.ams.org/notices/202401/rnoti-p93.pdf`) — это не политика для авторов.
   **Формулировка не выдумывается**: раскрытие в рукописи остаётся в нынешнем виде,
   как и предписано брифом.

Порядок закрытия тот же, что для S21: страницу открывает браузером автор и кладёт текст в
дерево. До этого пункт 1 остаётся `UNVERIFIED` целиком, пункт 2 — на опоре из S22.5, пункт 3
— как «не найдено».

**Проверено и не сработало, чтобы не пробовать заново:** curl с полным набором браузерных
заголовков (Chrome 140, `Accept`, `Accept-Language`, `Sec-Fetch-Mode: navigate`), `WebFetch`,
`pubs.ams.org` вместо `ams.org`, запрос к archive.org «Save Page Now» (ответ `520`). Прямо
отдаётся только `mathscinet.ams.org` (см. S22.4).

### S22.1 — AMS Author Handbook for Journals (основной добытый источник)

`sources/ams_2026-09-25/handbook_journals_wayback_20250610.pdf` — 32 страницы,
442 936 байт, SHA-256
`b9f46f59c5d69daff2b8ed777eaa8eec21a2411bbc648ca7a3160890dffdafc0`;
извлечение `…_20250610.txt` — 1 239 строк, 73 341 байт, SHA-256
`6489e86c621b8caa7670db6841499229f71d999e35d29a6df2cd6194a0ac03b4`
(pypdf из `.venv`, номера строк ниже — по нему).

Адрес `https://www.ams.org/arc/handbook/handbook-journals.pdf`, снимок Wayback
**2025-06-10** (`http://web.archive.org/web/20250610155335/…`), обращение **2026-09-25**.

**Аннотация обязательна.** Строки 237–240, дословно по выгрузке:

> All AMS journal articles (except book reviews) must contain anabstract. The
> abstract should contain no \cites or text references to the bibliography unless
> the bibliographic reference is fully supplied. For example, [3] is meaningless to
> the reader once the abstract is separated from the article.

`anabstract` в строке 237 — **артефакт извлечения**: pypdf склеил «an abstract» на разрыве
строки в PDF. Приведено как в выгрузке, чтобы цитата сверялась `grep`-ом; читается как «an
abstract».

Строка 425, в таблице topmatter:

> \begin{abstract}...\end{abstract} required

**MSC 2020 обязателен.** Строки 180–183:

> Determine the 2020 Mathematics Subject Classification numbers representing the
> primary and secondary subjects of the work. A list of these numbers can be found on
> the web at www.ams.org/msc. Enter the information with \subjclass[2020] where
> indicated in the template.

Строки 243–247:

> Unmarked, unnumbered footnotes on the first page of an article should include primary
> classification numbers according to the 2020 Mathematics Subject Classification scheme
> ( www.ams.org/msc) (required); grant information (optional); and key words and phrases
> describing the subject matter of the article (optional). Formatting is automatic when
> using an AMS document class.

Строки 517–520:

> To determine the classifications, use the 2020 Mathematics Subject Classification
> scheme, which can be accessed on the Web at www.ams.org/msc . Please use the full
> number; the two-digit code from the Contents of Mathematical Reviews is not sufficient.

**Расхождение внутри самого источника, записано, а не сглажено:** таблица topmatter в
строке 423 печатает `\subjclass[2010]{...} required`, тогда как проза в строках 180–183 и
517–520 требует `[2020]`, а строка 514 прямо предупреждает, что пропуск `[2020]`
подставит классификацию 1991 года. Берётся `[2020]` — за него два места прозы против одной
устаревшей строки таблицы.

**Библиография — amsrefs или BibTeX, литеральные номера не предусмотрены.** Строка 695:

> Bibliographies may be prepared using either amsrefs or BibTEX.

Строки 249–251:

> All bibliographic data must be incorporated into the article file. If you are using
> amsrefs, include this data in the appropriate place. If you are using BibTEX, insert
> the contents of the .bbl file into your .tex file; do not send the .bib file.

Строка 201:

> references will be replaced in production by corresponding entries in amsrefs

Это **и есть** основание для пункта 1 `TODO.md`: список, набранный руками, и ссылки,
напечатанные как литеральные `[1]`…`[12]`, в производстве AMS заменяются, то есть не
переживают его в том виде, в каком написаны. Отсрочка в `TODO.md` обоснована требованием
Experimental Mathematics к **финальному** файлу; здесь требование относится к тому же
этапу, но редакция под Math. Comp. пишется в отдельном файле, так что поданная редакция не
затрагивается и риск, которым отсрочка оплачена, не возникает.

**Чего в этом источнике нет:** слова `amsart` в нём не встречается ни разу (проверено
`grep -i`), только «AMS document class», «an AMS article document class» и «the template».
Требование именно `amsart` остаётся `UNVERIFIED`; проверяемое утверждение — слабее, см.
S22.2.

### S22.2 — «Produce Your Article», требования к набору

`sources/ams_2026-09-25/journal_produce_wayback_20250720.html` — 135 928 байт, SHA-256
`1ecbff7372a375f68e7b34e464c343c20acc884e1f2087383d2dadb1e1907f17`; извлечение
`…_20250720.txt` — 521 строка, SHA-256
`e16a3534e96509cc50e4687cee09d3e174211596f1666049199e4a09febd2901`.
Адрес `https://www.ams.org/arc/journals/journal-produce.html`, снимок Wayback
**2025-07-20**, обращение **2026-09-25**.

Строка 410 и далее — обязательная часть окружения:

> LaTeX (including AMS-LaTeX extensions

Строка 414:

> The AMS strongly encourages you to prepare your article using the appropriate LaTeX
> author package.

Mathematics of Computation в списке журналов с собственным пакетом присутствует (строка
425). В Wayback от пакета `mcom` сохранён только общий `Author_Handbook_Journals.pdf`
(снимок 2022-11-18), сами `.cls` и topmatter-шаблон — нет. **Поэтому:** «AMS настоятельно
рекомендует пакет журнала» — проверено; «требуется класс `amsart`» — нет.

### S22.3 — порядок подачи в журналы AMS

`sources/ams_2026-09-25/arc_journals_wayback_20251018.html` — 132 750 байт, SHA-256
`35ef9bc463ebc554f69a2ad2d722de19d6bc9189245324346ac3f12e2aa112e9`; извлечение
`…_20251018.txt` — 465 строк, SHA-256
`ab2e70dfd04ce9249676091a776afa6da1310af309d07b45059b99d651ccf4a2`.
Адрес `https://www.ams.org/arc/journals/index.html`, снимок Wayback **2025-10-18**,
обращение **2026-09-25**.

Строки 354–357:

> The AMS uses Centralized Manuscript Processing for initial submission to our journals.
> To verify originality, your article may be checked by the originality detection
> service. All articles accepted for publication in AMS Journals are peer reviewed by
> external reviewers.

Строки 363–372:

> Historically, the AMS has had a single-anonymous peer-review process in which the
> reviewers know who the authors of the manuscript are, but the authors do not have
> access to the information on who the peer reviewers are. In 2021, the AMS Council
> voted to transition to a double-anonymous peer review process in which both authors
> and referees of a given article remain anonymous to each other, and this transition is
> being rolled out across the research journal portfolio.

Строка 393 и далее:

> The preferred method for initial manuscript submission is to upload a PDF file for
> peer review in one of the following AMS journals:

— и Mathematics of Computation в этом списке (строка 400).

**Существенно для редакции.** Переход на **двойное слепое** рецензирование
«раскатывается по портфелю журналов», и про Math. Comp. персонально страница не говорит.
Если двойное слепое действует, то текст, в котором авторство видно из ссылок на
собственный публичный репозиторий и на записи Zenodo с именем автора, анонимность не
держит. Это **не** повод ослаблять воспроизводимость — но и не то, что можно решить, не
прочитав инструкции самого Math. Comp. Пункт входит в `UNVERIFIED` S22.0 (1).

### S22.4 — MSC2020, для выбора кодов

`sources/ams_2026-09-25/msc2020_2026-09-25.pdf` — 6 страниц, 2 602 444 байта, SHA-256
`549f7a7a63bf1c3e055852ca440ab62c9b594bba3a6f6d4db58220e2d4254840`,
адрес `https://mathscinet.ams.org/msnhtml/msc2020.pdf`, обращение **2026-09-25**.
Отдан напрямую, без Cloudflare. Это верхний уровень схемы (двузначные классы); строки
517–520 S22.1 требуют полного номера, поэтому конкретные коды выбираются по
`www.ams.org/msc` и заводятся отдельной записью, когда будут выбраны.

### S22.5 — «About Mathematics of Computation»: что известно и каким путём

Адрес, на который указал бриф: `https://pubs.ams.org/content?PageName=aboutmcom`; у него есть
двойник `https://www.ams.org/publications/journals/journalsframework/aboutmcom`. **Оба
отдают `403` с телом «Just a moment...»** (Cloudflare) — curl с браузерными заголовками,
`WebFetch`, и запрос к archive.org «Save Page Now» (ответ `520`). Успешных снимков в Wayback
ни у одного нет. Обращение **2026-09-25**.

**Что подтверждено выгрузкой — область журнала, снимок 2010 года.**
`sources/ams_2026-09-25/aboutmcom_wayback_20100420.html` — 13 889 байт, SHA-256
`656acb0e4362217a17cff8402323b676ff596245f3e6a050f5b4c1cf11813786`; извлечение
`…_20100420.txt` — 117 строк, SHA-256
`7a4746af1841189d20f5316a0a67da8e279596596eea468790d3843ff8e577af`. Снимок Wayback
**2010-04-20**, строки 20–28:

> This journal is devoted to research articles of the highest quality in computational
> mathematics. Areas covered include numerical analysis, computational discrete
> mathematics, including number theory, algebra and combinatorics, and related fields such
> as stochastic numerical methods. Articles must be of significant computational interest
> and contain original and substantial mathematical analysis or development of
> computational methodology.

Это **прямо подпирает жанр этой редакции**: «significant computational interest» **и**
«original and substantial mathematical analysis» — соединением, а не выбором. Но снимку
шестнадцать лет, и он помечен как снимок 2010 года, а не как текущая формулировка. О лимите
подач и о типе рецензирования страница 2010 года не говорит **ничего** — она отсылает к
отдельной странице «Submission for Peer Review» (строки 29–35). Так что предположение, что
лимит стоял там и раньше, выгрузкой не подтверждается.

**Что подтверждено только поисковым индексом, и не выгружено.**
`sources/ams_2026-09-25/aboutmcom_searchindex_2026-09-25.txt` — 47 строк, SHA-256
`642cdb813b99db75a6c67e322f591a8ff92766d9bd7e03348f2376748e97bbfa`. Это **протокол двух
запросов и ответов поискового инструмента, а не выгрузка страницы**; запросы и ответы
приведены в файле дословно. Два независимых запроса дали согласующиеся ответы, и оба указали
на ту же страницу:

1. **Одностороннее анонимное рецензирование** у Mathematics of Computation: рецензенты знают
   авторов, авторы рецензентов — нет.
2. **Право на отклонение без внешнего рецензирования** — по тематике либо по явной слабости
   содержания или изложения.
3. **Лимит: три подачи за любые 12 месяцев.**

**Как это засчитано.** Пересказ поискового индекса — не первоисточник: границы цитаты, дата
правки страницы и контекст каждой фразы им не устанавливаются. Поэтому пункты 1–3 стоят как
**подтверждённые поисковым индексом и не выгруженные**, и их надо перечитать в живом браузере
перед подачей. Все три — процедурные условия, не несущие числа статьи, поэтому такая опора
допустима для планирования и недопустима для утверждения в тексте.

**Что из этого снимается с шага 5.** Если одностороннее анонимное рецензирование
подтвердится, конфликт с разделом воспроизводимости исчезает: ссылки на публичный
репозиторий и на записи Zenodo с именем автора анонимности не нарушают, поскольку её для
авторов и нет. Фраза Author Handbook о раскатке двойного слепого по портфелю (S22.3) остаётся
поводом перепроверить это **непосредственно перед подачей**, а не сейчас — на сегодня две
записи противоречат друг другу, и более конкретная из них относится именно к Math. Comp.
