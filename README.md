# AI Literacy at FAU — slide deck

A beamer slide deck for AI literacy at Friedrich-Alexander-Universität
Erlangen-Nürnberg (FAU). The deck is aimed at **students, employees and
professors** alike and follows a relaxed *"5 × 5+"* guideline: roughly
5 bullets per slide, each ≤ ~8 words. The strict 5 × 5 form was loosened
so that bullets read as short sentences rather than cryptic noun phrases.

## Purpose

Bring every member of FAU to a shared, baseline understanding of:

1. **Why** AI literacy is urgent right now (capability, integrity,
   guidance gap).
2. **What** the UNESCO *AI competency framework for teachers* (2024)
   actually says.
3. **How** five recent essays from the AI frontier translate into
   concrete behaviour on campus.
4. **Where** FAU should go next — concrete action items for students,
   employees and professors.
5. **Which** four-module curriculum operationalises the framework on
   campus, including foundations in computer science, machine learning,
   and modern AI tooling (Python, LLM APIs, Claude Code, Codex,
   OpenCode).

The deck has **two explicit course goals**:

- A **course for everyone at FAU** — an open, foundational track for
  students, employees and professors. Lectures, case studies and short
  exercises mapped to UNESCO *Acquire / Deepen*.
- A **Master of honors** specialisation (**30 ECTS**) — a deep track for
  high-performing students. Four 6-ECTS module deep-dives plus a 6-ECTS
  honors thesis with an AI focus, mapped to UNESCO *Deepen / Create*.

The deck is meant to seed a campus-wide conversation, not to replace a
full training programme. It is short enough to be delivered in a
30–45-minute keynote or unpacked into a 90-minute workshop. The
**modules in section 5** define the natural follow-up curriculum.

## Plan / structure (35 slides)

| #  | Slide                                       | Role                |
|----|---------------------------------------------|---------------------|
| 1  | Title                                       | FAU brand title     |
| 2  | Outline                                     | Bullet list         |
| 3  | Section: *Why AI literacy cannot wait*      | Divider             |
| 4  | The urgency in one picture                  | Custom plot         |
| 5  | Three forces collide                        | Bullet list         |
| 6  | Section: *UNESCO AI competency framework*   | Divider             |
| 7  | Framework at a glance                       | Bullet list         |
| 8  | Five dimensions of AI competency            | Bullet list         |
| 9  | Three progression levels                    | Bullet list         |
| 10 | Acquire — baseline                          | Bullet list         |
| 11 | Deepen — integration                        | Bullet list         |
| 12 | Create — innovation                         | Bullet list         |
| 13 | Five guiding UNESCO principles              | Bullet list         |
| 14 | Section: *Five lessons from the frontier*   | Divider             |
| 15 | Lesson 1 — Mind the divide                  | Great AI divide     |
| 16 | Lesson 2 — Inside the engine                | Peering inside      |
| 17 | Lesson 3 — Detectors are losing             | AI writes detectors |
| 18 | Lesson 4 — Audit the citations              | Catching the liars  |
| 19 | Lesson 5 — Protect human craft              | Don't let the robots|
| 20 | Section: *FAU call to action*               | Divider             |
| 21 | For students                                | Bullet list         |
| 22 | For employees                               | Bullet list         |
| 23 | For professors                              | Bullet list         |
| 24 | FAU guiding principles                      | Bullet list         |
| 25 | Next steps for FAU                          | Bullet list         |
| 26 | Section: *Course outline*                   | Divider             |
| 27 | **Course goals**                            | The two-track aim   |
| 28 | **Two tracks, one curriculum**              | Open vs. honors     |
| 29 | **Module 1: Understanding AI**              | CS, ML, NN, LLMs    |
| 30 | **Module 2: AI at FAU**                     | Python, APIs, tools |
| 31 | **Module 3: Self-determined AI use**        | Autonomy, ethics    |
| 32 | **Module 4: AI and Society**                | Society, EU AI Act  |
| 33 | **Master of honors (30 ECTS)**              | The deep track      |
| 34 | References                                  | UNESCO + 5 essays   |
| 35 | Thank you                                   | Closing quote       |

Each content slide carries roughly **5 bullets of ≤ 8 words**. Section
dividers and figure/title/reference slides are exempt.

## The course modules

| Module                            | Maps to UNESCO                | Covers                                                |
|-----------------------------------|-------------------------------|-------------------------------------------------------|
| 1. Understanding AI               | AI foundations — *Acquire*    | CS basics, algorithms & data structures, ML basics, neural networks, LLMs & agents |
| 2. AI at FAU                      | AI foundations — *Deepen*     | Python for AI, LLM APIs & prompts, Claude Code, Codex, OpenCode, FAU policies & citation |
| 3. Self-determined AI use         | Human-centred mindset / Ethics — *Deepen* | UNESCO Acquire mapping, critical evaluation, AI-off practice, deskilling awareness, accountability |
| 4. AI and Society                 | Ethics of AI — *Create*       | AI ethics & rights, inclusion/equity/sustainability, EU AI Act, citizenship, democratic dialogue |

The mapping is shown on each module slide via the inline source line at
the bottom.

### Master of honors specialisation (30 ECTS)

The honors track is a depth path for high-performing FAU Master's
students who want to lead AI initiatives. Indicative structure (final
accreditation to be defined with the relevant FAU faculties):

| Component                                  | ECTS | UNESCO mapping              |
|--------------------------------------------|------|-----------------------------|
| Module 1 deep-dive (CS, ML, NN, LLMs)       | 6    | AI foundations — *Deepen*   |
| Module 2 deep-dive (Python, APIs, agents)   | 6    | AI foundations — *Deepen*   |
| Module 3 deep-dive (autonomy, ethics)       | 6    | Human-centred / Ethics — *Deepen* |
| Module 4 deep-dive (society, EU AI Act)     | 6    | Ethics of AI — *Create*     |
| Honors thesis with AI focus                 | 6    | *Create*                    |
| **Total**                                   | **30** | UNESCO *Acquire → Create*   |

Honors students complete the four module deep-dives with hands-on
projects, then a 6-ECTS thesis applying AI competencies to a real FAU
problem.

## Inline source attribution

Every content slide carries a small italic source line at the bottom
right (gray, scriptsize). This makes it possible to read the deck
slide-by-slide without losing the citation context. The full
bibliographic entries also appear on the dedicated **References**
slide.

Example: each *Lesson* slide cites the corresponding A. Maier substack
post with a clickable short URL; each UNESCO slide cites the specific
chapter or table of the framework.

## The urgency plot

A custom three-panel figure (`output_tex/figures/urgency_plot.py`) makes
the case for why AI literacy cannot wait:

- **Left** — frontier training compute on a log scale, ≈ 8 orders of
  magnitude in one decade, with ChatGPT and the *agentic frontier*
  highlighted.
- **Centre** — fabricated scientific citations per 10 000 papers,
  roughly **12 × growth** between 2023 and 2026, with the Lancet audit
  context box.
- **Right** — only **7 / 193** UNESCO member states had an AI
  competency framework or training programme for teachers by 2022.

The three panels together compress the deck's thesis into one image:
*capability is scaling, integrity is eroding, guidance is missing.*

Regenerate with:

```bash
cd output_tex/figures
python3 urgency_plot.py
```

Outputs: `urgency_plot.pdf` and `urgency_plot.png`. The deck embeds the
PDF.

## Content sources

- **UNESCO**, *AI competency framework for teachers*, Paris, 2024 —
  <https://unesdoc.unesco.org/ark:/48223/pf0000391104>.
  Used for: framework structure (5 dimensions × 3 levels = 15
  competency blocks), the *Acquire / Deepen / Create* descriptions, the
  guiding principles, the "7 / 193 countries" statistic, and the
  closing Giannini quote.
- **A. Maier**, *Don't let the robots steal our craft*, Substack —
  source for lesson 5 (deskilling / mis-skilling / never-skilling).
- **A. Maier**, *When the AI writes the detectors*, Substack — source
  for lesson 3 (75 % stylistic gap closed, detector decay, 20-iteration
  evasion).
- **A. Maier**, *The great AI divide: when free chatbots…*, Substack —
  source for lesson 1 (free chatbots vs. frontier agents).
- **A. Maier**, *Peering inside the engine: diving…*, Substack — source
  for lesson 2 (simple-loop core, 98 % infrastructure, seven safety
  layers, defence in depth).
- **A. Maier**, *Catching the liars: a massive audit*, Substack —
  source for lesson 4 and the citation panel of the urgency plot
  (12 × growth, 4 046 fakes, 2.47 M papers).

## Build

The deck builds with TeX Live 2025 (or any reasonably recent
distribution that includes `beamer`, `tikz`, `biber`, and `latexmk`).

```bash
cd output_tex
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

The output is `output_tex/main.pdf` (35 slides, 16 : 9).

To clean intermediate files:

```bash
cd output_tex
latexmk -C
```

## Repository layout

```
.
├── README.md                          this file
├── unesco_ai_competences.pdf          source UNESCO framework (1.1 MB)
└── output_tex/
    ├── main.tex                       the slide deck source
    ├── main.pdf                       compiled deck (35 slides)
    ├── bibliography.bib               (legacy, unused in this deck)
    ├── styles/                        FAU beamer theme (T. Roith, 2022)
    ├── template-art/                  FAU title images & word marks
    └── figures/
        ├── urgency_plot.py            Python source for the urgency figure
        ├── urgency_plot.pdf           figure embedded in slide 4
        └── urgency_plot.png           PNG version for previewing
```

## Notes on the bullet style

Each content slide aims for roughly **5 bullets of ≤ 8 words**. The
original 5 × 5 rule (5 bullets, 5 words each) turned out to be too
terse: bullets became cryptic noun phrases that needed the speaker to
decode them. The relaxed *"5 × 5+"* style preserves brevity while
letting bullets read as short, complete thoughts.

Slides that are *not* bullet lists — the title, section dividers, the
urgency figure, references and thank-you — are exempt by design, since
adding bullets to them would defeat their purpose.
