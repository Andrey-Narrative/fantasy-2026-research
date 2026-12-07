# Срез русскоязычной малой фантастики и фэнтези 2026 года (642 рассказа, 84 параметра)

Открытое литературоведческое и дата-исследование современной малой прозы.
**Автор:** Андрей Нарратив (писатель, создатель метода [«сим-нарратив»](https://github.io), судья IX Международного конкурса литературной фантастики «Кубок Брэдбери – 2026»).

## О границах выборки и подходе
В корпус вошли **642 уникальных рассказа** (после автоматической очистки от 482 дублей) с 6 литературных и конкурсных площадок 2026 года: *«Кубок Брэдбери»*, *«Пролёт фантазии» (весна и осень)*, *Author.Today*, *«Фабула»* и *«Проза.ру»*. Выборка сфокусирована преимущественно на фэнтези, мистике и смежных направлениях малой фантастической прозы.

Данные не претендуют на исчерпывающую картину всей литературы — это приглашение к размышлению, попытка нащупать живые сдвиги в темах, героях и интонациях 2026 года и повод для открытого обсуждения.

## Некоторые наблюдения по выборке
- **Локальная мифология вместо привычных шаблонов:** славянская, северная и фольклорная мифология (`I03`) встречается в **39,7%** рассказов (а в подборке «Кубка Брэдбери» — в **54,2%**), тогда как классические западные фэнтези-маркеры занимают скромную долю: драконы — **5,9%**, эльфы — **5,6%**, магические академии — **2,5%**.
- **Разница оптик между конкурсами и сетевыми платформами:** на конкурсах («Пролёт фантазии», «Кубок Брэдбери») заметно выше доля психологизма и глубокой саморефлексии (**25–28%** против **11,1%** на Author.Today), тогда как на Author.Today чаще встречаются светлые, примиряющие финалы (**26%** против **4–11,7%** на «Пролёте фантазии»).
- **Технологии на периферии:** тема ИИ, роботов и цифровых двойников (`I01`) в этой выборке затронута лишь в **3,4%** текстов.

## Структура репозитория
- `docs/01_CODEBOOK_v0.2.md` (`.docx`) — методология и расшифровка 84 переменных исследования.
- `docs/AI_WORKFLOW_GUIDE.md` — инструкция по работе с базой и шаблоны аналитических запросов.
- `scripts/run_analysis.py` — скрипт пакетного кодирования корпуса через LLM API.
- `scripts/make_full_stats.py` — скрипт формирования сводных таблиц.
- `results/MASTER_BASE_v0.2.xlsx` — обезличенный кодированный датасет по 642 рассказам (без полных текстов с соблюдением авторских прав).
- `results/FULL_PIVOT_TABLES.xlsx` и `results/FULL_STATS_ALL_84.md` — сводные проценты по всем 84 параметрам и 6 площадкам.
# A Cross-Section of Russian-Language Short Fiction and Fantasy 2026 (642 Stories, 84 Parameters)

An open literary and data research study of contemporary short prose. Author: Andrey Narrativ (writer, creator of the "sim-narrative" method, judge of the IX International Literary Fiction Competition "Bradbury Cup – 2026").

## On the boundaries of the sample and the approach

The corpus includes 642 unique stories (after automatic cleaning removed 482 duplicates) from 6 literary and competition platforms of 2026: "Bradbury Cup," "Flight of Fantasy" (spring and autumn), Author.Today, "Fabula," and "Proza.ru." The sample focuses primarily on fantasy, mysticism, and adjacent directions of short speculative fiction.

The data do not claim to be an exhaustive picture of all literature — this is an invitation to reflection, an attempt to sense living shifts in themes, heroes, and intonations of 2026, and a reason for open discussion.

## Some observations from the sample

- **Local mythology instead of familiar templates:** Slavic, Nordic, and folklore mythology (I03) appears in 39.7% of stories (and in the "Bradbury Cup" selection — in 54.2%), while classical Western fantasy markers occupy a modest share: dragons — 5.9%, elves — 5.6%, magical academies — 2.5%.
- **Difference of optics between competitions and online platforms:** in competitions ("Flight of Fantasy," "Bradbury Cup") the share of psychologism and deep self-reflection is noticeably higher (25–28% versus 11.1% on Author.Today), whereas on Author.Today bright, reconciling endings are more common (26% versus 4–11.7% on "Flight of Fantasy").
- **Technology on the periphery:** the theme of AI, robots, and digital doubles (I01) is touched upon in only 3.4% of texts in this sample.

## Repository structure

- `docs/01_CODEBOOK_v0.2.md` (`.docx`) — methodology and decoding of the 84 research variables.
- `docs/AI_WORKFLOW_GUIDE.md` — instructions for working with the database and templates for analytical queries.
- `scripts/run_analysis.py` — script for batch coding of the corpus via the LLM API.
- `scripts/make_full_stats.py` — script for generating summary tables.
- `results/MASTER_BASE_v0.2.xlsx` — anonymized coded dataset covering 642 stories (without full texts, in compliance with copyright).
- `results/FULL_PIVOT_TABLES.xlsx` and `results/FULL_STATS_ALL_84.md` — summary percentages for all 84 parameters and 6 platforms.
