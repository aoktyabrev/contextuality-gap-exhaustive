# Experimental Mathematics — фаза A, сбор фактов. 2026-09-09

> **ОТМЕНЁН, 2026-09-11.** Действующий отчёт — `EXPMATH_PHASE_A_2026-09-11.md`, написанный
> по самому файлу Instructions for Authors (`sources/uexm20_instructions_2026-09-09.txt`,
> `SOURCES.md §S21`). Текст ниже сохранён как запись того, что удалось установить, пока
> страница была закрыта Cloudflare.

> **ОТМЕНЁН В ЧАСТИ ИСТОЧНИКА, 2026-09-10.** Автор открыл Instructions for Authors
> браузером; правила журнала берутся **оттуда**, а не из групповых политик T&F, на
> которых построен текст ниже. Действующий документ — `EXPMATH_PHASE_A_REVISED_2026-09-10.md`.
> Одно расхождение зафиксировано отдельно: подача идёт через **ScholarOne**, а не через
> T&F Submission Portal, как значилось в архивном снимке 2026-05-03, использованном ниже.
> Текст ниже сохранён как запись того, что было установлено, пока IFA был недоступен.

Журнал: *Experimental Mathematics*, код `uexm20`, Taylor & Francis.
Print ISSN **1058-6458**, Online ISSN **1944-950X**, 4 выпуска в год.

Все выгрузки — в `sources/tandf_2026-09-09/`. Против каждого факта стоит URL, дата
обращения и файл выгрузки. Ничего не добрано по памяти.

---

## Главное, что нужно знать до фазы B

**Instructions for Authors журнала прочитать не удалось, и это блокирует три из шести
пунктов брифа.** Не «не нашлось» — доступ закрыт технически:

```
GET https://www.tandfonline.com/action/authorSubmission?show=instructions&journalCode=uexm20
HTTP/2 403
server: cloudflare
cf-mitigated: challenge
тело: «Just a moment...»                    2026-09-09 14:09:59 GMT
```

Это интерактивная проверка Cloudflare, а не бан по User-Agent: пробовались curl с
браузерным UA и WebFetch, оба 403. Выгрузка ответа и заголовков —
`sources/tandf_2026-09-09/uexm20_instructions_403_cloudflare.html` и
`…_403_headers.txt`.

**В Wayback этой страницы нет ни одного успешного снимка.** CDX по обеим формам URL:
единственные записи — `20200527023219` со статусом **403** и `20220120200256` со статусом
**302**. То есть архив её тоже никогда не получал.

Страница *About this journal* в архиве есть, и из неё взято многое из нижеследующего.
Но IFA — отдельная страница, и её содержимого нет нигде.

---

## Что установлено

### 1. Редакция

| факт | значение | источник |
|---|---|---|
| Editor-in-Chief | **Alexander Kasprzyk, University of Warwick, UK** | снимок Wayback `20260503145354` страницы `https://www.tandfonline.com/journals/uexm20/about-this-journal`, строки 217–218 выгрузки |
| Founding Editor | David B.A. Epstein, University of Warwick, UK | там же, строки 219–220 |
| Editorial Board | 22 человека, поимённо | там же, строки 221–244 |

Выгрузка: `sources/tandf_2026-09-09/uexm20_about_this_journal_wayback_20260503.txt`.

**Оговорка о свежести, важная.** Это снимок от **2026-05-03**, не сегодняшняя страница.
Что снимок нужен именно свежий, видно из сравнения с более старым (`20241007092012`,
тот же файл с суффиксом `_20241007`): за полтора года у главного редактора сменилась
аффилиация (Nottingham → Warwick), а состав совета вырос с 12 до 22 человек. Значит
поле живое, и четырёхмесячная давность — это допуск, а не гарантия. Помечено
**[архивный снимок 2026-05-03]**, а не «действующий на сегодня».

### 2. Рецензирование и система подачи

> «All submitted manuscripts are subject to initial appraisal by the Editors-in-Chief, and,
> if found suitable for further consideration, to peer review by independent and anonymous
> expert referees. All peer review is **single anonymized** and submission is online via the
> **Submission Portal**.»
> — снимок `20260503145354`, строки 97–98.

**Это тоже изменилось между снимками:** в версии 2024-10-07 та же фраза кончалась словами
«via **ScholarOne Manuscripts**». То есть журнал переехал на T&F Submission Portal. Прямая
проверка `https://mc.manuscriptcentral.com/uexm` сегодня → **HTTP 403** (тот же Cloudflare),
подтвердить или опровергнуть переезд этим способом нельзя.

Механика портала — `https://authorservices.taylorandfrancis.com/publishing-your-research/making-your-submission/using-taylor-francis-submission-portal/`,
обращение 2026-09-09, выгрузка `tf_submission_portal.txt`. Файлы, которые он требует
(строки 26–33): рукопись с данными авторов (титульный лист, аннотация, ключевые слова,
основной текст, литература); анонимная версия — **только** для журналов с
double-anonymous (у нас single anonymized, значит не нужна); файлы рисунков; файлы
таблиц; «any extra files – such as **supplemental material** or biographical notes».
На первой странице формы (строка 101) — «a series of declarations».

Publication office: Taylor & Francis Group, 530 Walnut Street, Suite 850, Philadelphia,
PA 19106.

### 3. Политика по ИИ — групповая

Два действующих документа, оба открылись сегодня напрямую.

**(a) `https://taylorandfrancis.com/our-policies/ai-policy/`**, обращение 2026-09-09,
выгрузка `tf_ai_policy.txt`. Дословно, строки 15–29 выгрузки:

> «Taylor & Francis supports the **responsible use** of Generative AI tools that respect
> high standards of data security, confidentiality, and copyright protection in cases such
> as: Idea generation and idea exploration; Copyediting, language improvement and
> translations; Interactive online search with LLM-enhanced search engines; Literature
> classification; **Coding assistance**.»

> «Note that some journals may not allow use of Generative AI tools beyond language
> improvement, therefore authors are advised to review the “Instructions for authors” on the
> journal homepage prior to submission.»

> «**Generative AI tools must not be listed as an author** … **Authors must clearly
> acknowledge within the article or book any use of Generative AI tools** through a statement
> that includes: the full name of the tool used (with version number), how it was used and
> the reason for use. For article submissions, a specific statement of AI usage disclosure
> must be included.»

Запрещено (строка 31–34): «Text or code generation **without rigorous revision**»;
синтетические данные вместо отсутствующих без надёжной методики; генерация неточного
содержания.

**(b) `https://authorservices.taylorandfrancis.com/editorial-policies/using-ai-in-your-research-and-manuscript-preparations/`**,
обращение 2026-09-09, выгрузка `tf_using_ai_authors.txt`. Здесь — форма декларации и
таблица разрешённого. Требуемые четыре пункта (строки 14–18):

> «Include a statement disclosing whether and how you used generative AI in your research or
> manuscript preparation. Your statement should cover:
> • Originality and accuracy of content has been confirmed by the authors.
> • The name and version number of the AI tool used.
> • Confirmation the authors have checked terms of use for the specific AI tool used, and
>   therefore confirm suitability for publication.
> • Confirmation the authors take full responsibility for the integrity of the whole content,
>   including accuracy of references.»

Из таблицы (строки 22–73), два ряда, которые решают дело для нас:

| Use case | Permitted | Additional declaration |
|---|---|---|
| **Drafting manuscript text** | **No** — «Taylor & Francis does not allow generative AI to create a first draft of a manuscript or sections of a manuscript.» | n/a |
| **Software coding assistance** | **Yes** — «generative AI can be used to generate software code as long as it has been reviewed and verified by the author for accuracy.» | **n/a** |

Также Yes: copyediting и языковая правка («cannot be used to create or conclude the
argument of an article»), reference management (проверка ссылок на авторе), idea
generation and exploration, визуализация данных (с указанием инструмента и версии
**в подписи к рисунку**).

**Где ставить заявление — групповые документы не говорят** для общего случая. Названы
только три частных: для перевода — ответственный автор в декларации и благодарности; для
«research methodologies involving AI tools» и обзоров литературы — «the methods section
must also fully detail the use of generative AI», **в дополнение** к общему Declaration of
AI use; для рисунков — подпись к рисунку. Общего «Methods или Acknowledgements» в тексте
политики нет. Место определяет IFA журнала — а он не открылся.

### 4. Права по подписному треку

`https://authorservices.taylorandfrancis.com/publishing-your-research/moving-through-production/copyright-for-journal-authors/`,
обращение 2026-09-09, выгрузка `tf_copyright_journal_authors.txt`, строки 32–34:

> «In the subscription model … the owner of the applicable journal (e.g. a learned society or
> Taylor & Francis) typically requires a transfer or **“assignment” of the copyright** in the
> article. … the author (or copyright owner of the article, if different) signs an author
> publishing agreement. The agreement incorporates the necessary transfer of copyright.»

Что остаётся у автора после assignment (строки 35–43): авторство; собственные патенты и
товарные знаки; печатные копии для своей лекции или курса на некоммерческой основе;
рассылка бесплатных eprints; включение статьи в диссертацию; доклад на конференции с
раздачей печатных копий на некоммерческой основе; выкладывание **AOM / Accepted
Manuscript** на персональный, кафедральный или институциональный репозиторий — с
эмбарго, длина которого у каждого журнала своя.

> «Also, there may be some circumstances where Taylor & Francis will accept a
> **non-exclusive license, in lieu of an assignment**, for publication in a subscription
> journal. These options can be addressed during the production process, where applicable.»
> — строка 65.

Таблица переиспользования (строки 69–77): при Assignment для третьих лиц distribution,
derivative works, translation, adaptation, commercial reuse — все **NO**; original author
credited — YES.

Гибридный журнал: Open Select, APC только если выбирать open access; «If you choose not to
publish open access in this journal, there is no APC» (снимок `20260503145354`, строка 285).

### 5. Данные и внешний репозиторий

Шаблон data availability statement для нашего случая —
`https://authorservices.taylorandfrancis.com/data-sharing/share-your-data/data-availability-statements/`,
обращение 2026-09-09, выгрузка `tf_data_availability_statements.txt`, строки 29–31:

> «**Data openly available in a public repository that issues datasets with DOIs** — “The data
> that support the findings of this study are openly available in [repository name e.g
> “figshare”] at http://doi.org/[doi], reference number [reference number].” — Policy: **All**»

`https://authorservices.taylorandfrancis.com/data-sharing-policies/repositories/`,
обращение 2026-09-09, выгрузка `tf_repositories.txt`: **Zenodo назван в списке
рекомендованных репозиториев** (строки 27, 65), и (строка 30):

> «We encourage authors to select a data repository that issues a persistent identifier,
> preferably a Digital Object Identifier (DOI), and has established a robust preservation
> plan…»

То есть депонирование базы Даниэльсена на Zenodo с DOI попадает ровно в форму, которую
T&F просит, и citing по DOI — их собственный шаблон.

### 6. Формат, шаблон, стиль ссылок

`https://authorservices.taylorandfrancis.com/publishing-your-research/writing-your-paper/formatting-and-templates/`
и `…/making-your-submission/format-free-manuscript-submission/`, обращение 2026-09-09,
выгрузки `tf_formatting_and_templates.txt`, `tf_format_free_submission.txt`.

Обе страницы отвечают одинаково и по существу отсылают к IFA:

> «**Some** of our journals accept manuscripts that use a LaTeX template. Please check the
> instructions for authors on your chosen journal's homepage … Your journal may provide a
> link to its specific template in the instructions for authors' section.»

> «Over 850 of our journals now accept manuscript submissions using any consistent text and
> citation format… **The instructions for authors for your chosen journal will tell you
> whether it offers format-free submission.**»

Значит: принимает ли *Experimental Mathematics* LaTeX, какой у него шаблон, какой стиль
ссылок и работает ли у него format-free — определяется **только** IFA.

---

## UNVERIFIED — список, который закрывается одной страницей

Всё нижеследующее живёт в Instructions for Authors журнала и получено быть не может, пока
страницу не откроют в браузере вручную:

    https://www.tandfonline.com/action/authorSubmission?show=instructions&journalCode=uexm20

1. **UNVERIFIED — собственная политика журнала по ИИ.** Групповая прямо допускает, что
   журнал сужает разрешённое до языковой правки. Для нас это решающий пункт: модель писала
   код, а «Software coding assistance» разрешён на групповом уровне. Если *Experimental
   Mathematics* сузил — формулировка disclosure меняется целиком, а возможно и то, подаётся
   ли работа сюда.
2. **UNVERIFIED — куда ставить Declaration of AI use.** Групповые документы называют место
   только для трёх частных случаев. Раздел (Methods, Acknowledgements, отдельный
   Declaration) задаёт IFA.
3. **UNVERIFIED — принимается ли LaTeX и какой шаблон.**
4. **UNVERIFIED — стиль ссылок** и работает ли format-free submission. Сейчас список
   литературы сделан под E-JC (нумерованный, по алфавиту первого автора,
   `[src: STEP8_REPORT_2026-09-07.md, строка 147]`).
5. **UNVERIFIED — supplementary data:** принимаются ли, в каком объёме, и как журнал просит
   ссылаться на внешний репозиторий. На уровне T&F Submission Portal «supplemental material»
   среди «any extra files» есть; журнальных ограничений не видно.
6. **UNVERIFIED — эмбарго на AOM/AM** для этого журнала (у каждого своё, ищется через Open
   Access Options Finder на tandfonline — тот же заблокированный хост).
7. **UNVERIFIED — текст publishing agreement.** Соглашение не публикуется заранее: T&F
   пишет, что оно «issued» автору в процессе производства. Публично доступно только описание
   его действия (§4 выше), не сам инструмент. Это не следствие блокировки Cloudflare — этой
   страницы нет и в открытом виде.
8. **UNVERIFIED (свежесть) — состав редакции и система подачи** на сегодня. Взяты из снимка
   2026-05-03; поле подвижное, см. §1.

Чтобы закрыть 1–6, достаточно открыть одну страницу и сохранить её. 7 закроется только при
подаче. 8 — открыть `https://www.tandfonline.com/journals/uexm20/about-this-journal`.
