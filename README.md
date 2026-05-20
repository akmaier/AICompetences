# AI Literacy at FAU — slide deck

A beamer slide deck for AI literacy at Friedrich-Alexander-Universität
Erlangen-Nürnberg (FAU). The deck is aimed at **students, employees and
professors** alike and follows the **5 × 5 rule**: at most 5 bullets per
slide, at most 5 words per bullet.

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

The deck is meant to seed a campus-wide conversation, not to replace a
full training programme. It is short enough to be delivered in a
30–45-minute keynote or unpacked into a 90-minute workshop. The
**modules in section 5** define the natural follow-up curriculum.

## Plan / structure (33 slides)

| #  | Slide                                       | Role                |
|----|---------------------------------------------|---------------------|
| 1  | Title                                       | FAU brand title     |
| 2  | Outline                                     | 5 outline bullets   |
| 3  | Section: *Why AI literacy cannot wait*      | Divider             |
| 4  | The urgency in one picture                  | Custom plot         |
| 5  | Three forces collide                        | 5 × 5 bullets       |
| 6  | Section: *UNESCO AI competency framework*   | Divider             |
| 7  | Framework at a glance                       | 5 × 5 bullets       |
| 8  | Five dimensions of AI competency            | 5 × 5 bullets       |
| 9  | Three progression levels                    | 5 × 5 bullets       |
| 10 | Acquire — baseline                          | 5 × 5 bullets       |
| 11 | Deepen — integration                        | 5 × 5 bullets       |
| 12 | Create — innovation                         | 5 × 5 bullets       |
| 13 | Five guiding UNESCO principles              | 5 × 5 bullets       |
| 14 | Section: *Five lessons from the frontier*   | Divider             |
| 15 | Lesson 1 — Mind the divide                  | Great AI divide     |
| 16 | Lesson 2 — Inside the engine                | Peering inside      |
| 17 | Lesson 3 — Detectors are losing             | AI writes detectors |
| 18 | Lesson 4 — Audit the citations              | Catching the liars  |
| 19 | Lesson 5 — Protect human craft              | Don't let the robots|
| 20 | Section: *FAU call to action*               | Divider             |
| 21 | For students                                | 5 × 5 bullets       |
| 22 | For employees                               | 5 × 5 bullets       |
| 23 | For professors                              | 5 × 5 bullets       |
| 24 | FAU guiding principles                      | 5 × 5 bullets       |
| 25 | Next steps for FAU                          | 5 × 5 bullets       |
| 26 | Section: *Course outline*                   | Divider             |
| 27 | Course at a glance                          | Module overview     |
| 28 | **Modul 1: Künstliche Intelligenz verstehen** | CS, ML, NN, LLMs  |
| 29 | **Modul 2: KI im Studium und an der FAU**   | Python, APIs, tools |
| 30 | **Modul 3: Selbstbestimmter Einsatz von KI** | Autonomy, ethics   |
| 31 | **Modul 4: KI und Gesellschaft**            | Society, EU AI Act  |
| 32 | References                                  | UNESCO + 5 essays   |
| 33 | Thank you                                   | Closing quote       |

Each content slide carries exactly **5 bullets of ≤ 5 words** (the 5 × 5
rule). Section dividers and figure/title/reference slides are exempt.

## The course modules

| Modul                                       | Maps to UNESCO                | Covers                                                |
|---------------------------------------------|-------------------------------|-------------------------------------------------------|
| 1. Künstliche Intelligenz verstehen         | AI foundations — *Acquire*    | CS basics, algorithms & data structures, ML basics, neural networks, LLMs & agents |
| 2. KI im Studium und an der FAU             | AI foundations — *Deepen*     | Python for AI, LLM APIs & prompts, Claude Code, Codex, OpenCode, FAU policies & citation |
| 3. Selbstbestimmter Einsatz von KI          | Human-centred mindset / Ethics — *Deepen* | UNESCO Acquire mapping, critical evaluation, AI-off practice, deskilling awareness, accountability |
| 4. KI und Gesellschaft                      | Ethics of AI — *Create*       | AI ethics & rights, inclusion/equity/sustainability, EU AI Act, citizenship, democratic dialogue |

The mapping is shown on each module slide via the inline source line at
the bottom.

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

The output is `output_tex/main.pdf` (33 slides, 16 : 9).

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
    ├── main.pdf                       compiled deck (33 slides)
    ├── bibliography.bib               (legacy, unused in this deck)
    ├── styles/                        FAU beamer theme (T. Roith, 2022)
    ├── template-art/                  FAU title images & word marks
    └── figures/
        ├── urgency_plot.py            Python source for the urgency figure
        ├── urgency_plot.pdf           figure embedded in slide 4
        └── urgency_plot.png           PNG version for previewing
```

## Notes on the 5 × 5 rule

The rule is a soft constraint on cognitive load, not a typographic
straitjacket. The deck applies it strictly to every bullet-list slide
(slides 2, 5, 7–13, 15–19, 21–25, 27–31). Slides that are *not* bullet
lists — the title, section dividers, the urgency figure, references
and thank-you — are exempt by design, since adding bullets to them
would defeat their purpose.

Hyphenated compounds (`teacher–AI–student`, `AI-assisted`,
`year-on-year`, `AI-off`) and short module labels (`Modul 1:`,
`Modul 2:`, …) are counted as one word each.
