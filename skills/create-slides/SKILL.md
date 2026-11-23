---
name: create-slides
description: |
  Scaffold a new LaTeX Beamer slide deck from the Amiet template (16:9, white
  background, blue #0053D6 accents, Source Sans Pro, dot navigation, wave
  title background). Use when: starting a new presentation and wanting a
  ready-to-compile Beamer project with theme, Makefile, build/ folder,
  numbered statement boxes, appendix with back-links, and example slides.
  Also covers rhetoric design, iterative compile-review-fix workflow,
  and multi-agent quality review for finished or in-progress decks.
license: MIT
metadata:
  author: custom
  version: "3.0.0"
---

# create-slides — LaTeX Beamer Scaffold & Design Guide

This skill does two things:
1. **Scaffold** a new slide deck from the Amiet template (Steps 1–5).
2. **Guide** the design, rhetoric, compile workflow, and quality review of any
   Beamer deck — whether freshly scaffolded or brought in from existing content.

All skill assets live next to this `SKILL.md` (referred to below as
`<skill>`, e.g. `~/.claude/skills/create-slides` or `~/.codex/skills/create-slides`):

```
<skill>/
├── SKILL.md
├── scaffold.sh             # copies template/ into a new project and creates build/
├── rhetoric.md             # full rhetoric framework
├── tikz-snippets.tex       # DAGs, event studies, DiD, pipelines, RD (AmietBlue accents)
└── template/               # the complete project, copied verbatim by scaffold.sh
    ├── slides.tex
    ├── beamerthemeAmiet.sty
    ├── Makefile
    ├── gitignore           # becomes .gitignore in the project
    ├── figures/            # title-waves.pdf, random-assignment.tex
    ├── scripts/            # generate_title_background.py
    ├── tables/
    └── licenses/           # attribution for the wave geometry
```

## Usage

```
/create-slides [path]
```

`path` is the directory where the slides project should be created.
If omitted, use `documents/slides/` relative to the current working directory.
If the target directory already exists and contains files, ask the user before
overwriting (and only then pass `--force` to the scaffold script).

If the user brings **existing content** (a paper, notes, a prior deck, or a
short research description), treat this as a redesign/generation task: scaffold
the template, then populate it with restructured content following the rhetoric
and design principles in this skill.

---

## Step 1 — Gather inputs

Ask the user for the following. Accept anything they provide and use sensible
defaults for anything left blank.

| Field | Prompt | Default |
|-------|--------|---------|
| `TITLE` | Full presentation title | `Your presentation title` |
| `SHORT_TITLE` | Short title for footer | *(first 4 words of title)* |
| `SUBTITLE` | Subtitle (optional) | *(none)* |
| `AUTHORS` | Author name(s) with one affiliation each | `Pascal Amiet, University of Geneva` |
| `SHORT_AUTHORS` | Short author(s) for footer | *(last name(s); `X et al.` for 3+)* |
| `VENUE` | Conference or seminar name | `Seminar / Conference` |
| `DATE` | Presentation date | `\today` |
| `CONTACT` | Email and website for the closing slide | *(keep the template's)* |
| `SECTIONS` | Section names (keep labels short: 4–5 fit the top bar) | Introduction, Method, Results, Conclusion |
| `MACROS` | Project-specific LaTeX macros (optional) | *(none)* |
| `AUDIENCE` | Who is this for? (e.g., "PhD seminar", "conference", "undergrads") | *(general academic)* |
| `SOURCE` | Existing content to restructure: paper, notes, prior deck (optional) | *(none)* |
| `CODE_LANG` | Code language for figures: R, Python, Stata (optional) | *(none)* |

If the user invokes the skill with a short description (e.g.
`/create-slides "DML and negative weights in DiD"`), treat that string as the
title and infer a draft subtitle and audience from it — tell the user what you assumed.

---

## Step 2 — Scaffold the project (automatic)

Run the scaffold script. It copies the entire template, renames `gitignore` to
`.gitignore`, and creates the `build/` folder:

```bash
bash <skill>/scaffold.sh <path>            # refuses a non-empty target
bash <skill>/scaffold.sh <path> --force    # only after the user agreed to overwrite
```

Resulting project:

```
<path>/
├── slides.tex            # Main Beamer file (metadata + example slides)
├── beamerthemeAmiet.sty  # Theme: palette, fonts, navigation, boxes, title page
├── Makefile              # make / make watch / make open / make clean / make distclean
├── .gitignore            # ignores build/ and stray aux files
├── slides.pdf            # Compiled deck, copied here from build/ (after Step 4)
├── build/                # All LaTeX auxiliary files and the raw PDF (latexmk -outdir)
├── figures/              # title-waves.pdf, random-assignment.tex, your figures
├── scripts/              # generate_title_background.py, your figure scripts
├── tables/               # .tex table fragments
└── licenses/             # react-bits-LICENSE.md (wave geometry attribution)
```

Never hand-copy individual files instead of running the script: the theme,
the wave background and the Makefile must all be present for the deck to compile.

---

## Step 3 — Fill `slides.tex`

Edit `<path>/slides.tex` in place. The template contains **working example
slides** (not `\ph{}` placeholders); replace them with the user's content.

**Metadata** (preamble):

| Template text | Replace with |
|---------------|-------------|
| `\title[Presentation title]{Your presentation title}` | `\title[SHORT_TITLE]{TITLE}` |
| *(no subtitle)* | add `\subtitle{SUBTITLE}` if given |
| `\author[Amiet et al.]{…}` short form | `SHORT_AUTHORS` |
| `\titleauthor{Name}{Affiliation}` columns separated by `\and` | one column per author; delete unused columns (the template has three) |
| `\date{Seminar / Conference\\[2mm]\today}` | `\date{VENUE\\[2mm]DATE}` |
| Closing slide `mailto:` and website links | `CONTACT` |

**Sections** — use `\section{...}` (short labels, or `\section[Short]{Long}`).
Each frame becomes a clickable dot in the top bar. Add `\sectionframe` right
after `\section{}` for an optional divider slide.

**Project-specific macros** — insert after the `\pdfstringdefDisableCommands`
line in the preamble. `\indep` and `\ind{}` are already defined in the theme.

**Example slides to replace or delete** — research-question hook, motivation,
literature (grouped author–year), key equation, definition + theorem,
assumption + proposition, results table, TikZ figure, takeaways, closing
"Thank you" slide with waves, and three appendix slides with back-links.
Keep the title and closing frames' wave-background wrappers intact.

**Populating from existing content** — apply the rhetoric framework (see
[Rhetoric Design](#rhetoric-design)) to restructure the material before writing slides.

**Accent color** (only if the user asks for a different color) — change
`\definecolor{AmietBlue}{HTML}{0053D6}` in `beamerthemeAmiet.sty`, then update
`accent = (0,83/255,214/255)` in `scripts/generate_title_background.py` and run
`python3 scripts/generate_title_background.py` to regenerate `figures/title-waves.pdf`.

---

## Step 4 — Compile and review

### 4a — Code-first workflow (if figures are needed)

Always generate figures **before** inserting them. Never insert a placeholder
`\includegraphics` path that does not yet exist in `figures/`.

```
run script → verify PNG/PDF output → insert into slides.tex → compile
```

Save each figure script as a standalone file in `scripts/` so the user can
rerun it independently.

### 4b — Initial compile

```bash
cd <path> && make
```

`make` runs `latexmk -pdf -outdir=build`, so every auxiliary file lands in
`build/` and `slides.pdf` is copied to the project root. Report whether it
succeeded. If it fails, show the first error from `build/slides.log`.
Recompile after changing sections or frame labels (navigation dots and
`\inserttotalframenumber` need a second pass; latexmk handles this).

### 4c — Fix ALL compilation warnings

Check `build/slides.log` for and eliminate **every** instance of:
- Overfull hbox / underfull hbox
- Overfull vbox / underfull vbox

No matter how small or inconsequential they appear. These warnings mean LaTeX
is making layout compromises you did not authorize.

Recompile after fixing.

### 4d — Check for silent visual errors

**Compilation success does not mean visual success.** These problems do NOT
produce errors or warnings but ruin the deck:

**Tikz:**
- Shape size constraints forcing label misplacement
- Arrows pointing to wrong locations
- Coordinate systems misaligned

**Software-generated graphics (ggplot2, matplotlib, Stata):**
- Axis labels cut off or overlapping
- Legend placement obscuring data
- Text sizing inconsistent with slide aesthetic
- Coordinate / position constraints wrong

To check, explicitly ask: "Do the coordinate values match the intended visual
placement?" — do not assume the figure looks correct without verifying.
Render pages to PNG (`pdftoppm -png -r 60 slides.pdf build/page`) and look at them.

### 4e — Multi-agent review (for substantive decks)

For a full deck going to a seminar or conference, run two review passes after
the initial compile:

**Reviewer 1 (Rhetoric & Flow):** Evaluates narrative arc, MB/MC balance across
slides, technical rigor, and whether the argument structure follows the audience
type guidelines below.

**Reviewer 2 (Graphics Specialist):** Checks ONLY graphics — Tikz positioning
vs. intended positioning, ggplot/matplotlib label placement, numerical accuracy
in figures, coordinate/position constraint conflicts.

Incorporate feedback from both reviewers and recompile a final time.

---

## Step 5 — Report to the user

Confirm what was created and print the full file path to `slides.tex`.
Remind the user to:
- Replace any remaining example slides with real content
- Add figures to `figures/`, table fragments to `tables/`, scripts to `scripts/`
- Link appendix frames to main slides via `label=` + `\hyperlink{…}{\beamergotobutton{…}}`
  and back via `\beamerreturnbutton`
- Build with `make` (or `make watch` while editing); `make clean` deletes `build/`

---

---

## Rhetoric Design

> Read `rhetoric.md` — it sits in the same directory as this SKILL.md file.
> It contains the full framework: Aristotelian modes, MB/MC optimization,
> visual grammar, common failures, and context-specific applications.
> Load it whenever you are populating slide content or reviewing a deck's
> argument structure. The summary below covers the most frequently needed rules.

### Narrative arc

Every presentation follows one of two patterns depending on audience:

**Academic research (seminars, conferences):**
```
Hook / motivation (10%)  →  Setup & literature (20%)  →  Method (30%)  →  Results (30%)  →  Conclusion & next steps (10%)
```

**General / applied audience:**
```
WHAT — hook, problem statement (10%)
WHY  — stakes, context, why now (30%)
HOW  — solution, method, evidence (50%)
CLOSE — takeaways, next steps (10%)
```

The hook comes first. Never open with definitions, background, or an agenda
slide before the audience knows why they should care.

### Slide-level rules

1. **One idea per slide.** If you need "and" in the title, split the slide.
2. **Titles as assertions,** not labels. "Estimates are robust to clustering"
   beats "Robustness checks."
3. **5–7 words per bullet.** Slides are speaking cues, not scripts.
4. **Visual over text.** A well-labeled figure beats three bullet points.
5. **Readable from the back.** Body text minimum 18pt; Beamer's defaults satisfy
   this — do not shrink fonts to fit more content.

### Cognitive load balance (MB/MC equivalence)

The goal is NOT to maximize information density. The goal is **smoothness**: a
consistent cognitive load throughout, so the audience isn't overwhelmed on
slide 8 and bored on slide 14.

**Allowed exception — "jump scares":** a deliberate, brief spike in density for
rhetorical effect (a striking statistic, a surprising result). These must be
*intentional*, not accidents of poor layout.

### Presentation types and timing

**Research seminar / conference (20–30 min):**
| Segment | Content | Time |
|---------|---------|------|
| Introduction | Motivation, question, contribution, lit | 5 min |
| Methodology | Setup, estimand, method | 7–8 min |
| Results | Main findings, robustness | 8–10 min |
| Conclusion | Summary, next steps | 2–3 min |
| Q&A | — | 5–10 min |

**PhD workshop / work-in-progress (45–60 min):**
Allocate more time to methodology and open questions; plan for longer discussion.

**Short talk / lightning (10 min):**
Lead with the result. One slide per: motivation, method, main finding, implication.

### Audience calibration

**PhD seminar:**
Assume strong technical background but varying exposure to your specific method.
Emphasize intuition alongside formal results. State the identification assumption
clearly and early.

**Conference (specialists):**
State identification strategy in slide 2. Key results need one clear figure each.
Skip derivations; cite the paper.

**Conference (mixed field):**
More context, less jargon. Lead with economic significance, not statistical.

**Undergraduate course:**
One concept per slide. Worked examples over proofs. Return to the motivating
question at the end of every section.

---

## Anti-patterns to avoid

- Opening with "Today I'm going to talk about…"
- Reading slides verbatim
- Agenda slide before the hook
- Shrinking font to fit more text
- More than one figure per slide (unless explicitly comparing two)
- Overfull/underfull warnings left in the log
- Appendix frames that advance the main slide counter
- Apologizing for preliminary results

---

## LaTeX & Beamer Conventions

- **Theme**: `\usetheme{Amiet}` (`beamerthemeAmiet.sty`, must sit next to
  `slides.tex`). White background, black text, `AmietBlue` (#0053D6) accents,
  `AmietMuted` (#686C6D) for affiliations/notes, `AmietInk`, `AmietLine`.
  Source Sans Pro for text, Bera Mono for navigation and footer, Latin Modern math.
- **Document class**: `\documentclass[12pt,aspectratio=169,t]{beamer}` — 16:9,
  top-aligned frames. Compiles with pdfLaTeX (also XeLaTeX/LuaLaTeX).
- **Navigation**: miniframes outer theme — each frame is a dot under its section
  in the top bar; the current frame is filled. Keep 4–5 short section labels.
- **Footer**: short author · short title · frame number / total.
- **Title page**: three `\titleauthor{Name}{Affiliation}` columns joined by `\and`;
  venue and date on separate lines. Wave background is scoped to the title and
  closing frames via a `{ \setbeamertemplate{background}{…} … }` group.
- **Statement boxes**: `definition`, `theorem`, `assumption`, `proposition`, `proof`
  — sharp-cornered blue boxes, each with its own counter, optional `[Name]`.
  Proofs get an automatic QED symbol. `block` stays plain white with bold title.
- **Section divider**: `\sectionframe` right after `\section{}` (optional).
- **Appendix**: `\appendix` (via `appendixnumberbeamer`) — appendix frames have
  separate numbering and navigation and do not inflate the main total.
  Link with `label=` frames, `\hyperlink{label}{\beamergotobutton{…}}` from the
  main slide and `\beamerreturnbutton` back.
- **Figures / tables**: standard `figure` / `table` environments with `\caption`
  and `\label`; table captions above, figure captions below; notes in
  `\scriptsize\textcolor{AmietMuted}{…}`. Figures in `figures/`, referenced as
  `figures/FILENAME`; TikZ diagrams as `\input{figures/NAME.tex}`.
- **Packages preloaded**: amsmath, amssymb, bm, booktabs, tikz (arrows.meta),
  fontawesome5, appendixnumberbeamer.
- **Math helpers**: `\indep`, `\ind{}` (indicator), `\muted{}`.
- **Emphasis**: `\textbf{}` for key ideas; `{\color{AmietBlue}\textbf{…}}` for
  group headings (literature, takeaways). Do not shrink fonts to fit content.
- **Build**: `make` (compile into `build/`, copy `slides.pdf` to root),
  `make watch` (recompile on save), `make open` (compile + open PDF),
  `make clean` (delete `build/`), `make distclean` (also delete `slides.pdf`).
- **Requirements**: TeX Live / MacTeX with Beamer, sourcesanspro, bera, lm,
  fontawesome5, TikZ, booktabs, appendixnumberbeamer, latexmk. On Overleaf,
  upload the whole folder and use pdfLaTeX with `slides.tex` as main file.
- **TikZ diagrams**: ready-to-paste snippets for DAGs, event study timelines,
  DiD 2×2 tables, methodology pipelines, and RD cutoff diagrams live in
  `tikz-snippets.tex` in the same directory as this SKILL.md. Read that file
  and copy the relevant snippet into the frame (or into `figures/NAME.tex`).
  Each snippet needs `\usetikzlibrary{...}` calls noted in its header comment —
  add them to the preamble if not already present.
