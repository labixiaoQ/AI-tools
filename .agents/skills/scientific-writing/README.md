<div align="center">

# scientific-writing

**A Claude Code skill of a working scientific‑writing coach.**

🇨🇳 Chinese version: [**scientific-writing-zh**](https://github.com/YuanZHAO321/scientific-writing-zh)

</div>

---

## What is this?

A [Claude Code](https://claude.com/claude-code) **skill** of a actionable guidance you can use
while writing, editing, reviewing, and presenting research.

Once installed, Claude consults the skill **automatically** whenever you're working on
a paper, abstract, title, figure, reviewer response, or talk — even from a casual
prompt like *"make this paragraph tighter"* or *"is this abstract okay?"*

The book's principles apply to any
field.

## What it covers

The skill spans the **full research‑communication lifecycle**:

- deciding whether/where to publish, choosing a target journal, page proofs, marketing
- motivation, brainstorming, outlining, the first draft
- paper structure — title, abstract, introduction, methods, results, discussion, conclusion
- prose craft — paragraphs, sentences, words (the editing engine)
- revision — the writing/editing funnel, CPR, précis
- figures, tables, equations, and citations
- authorship, author order, plagiarism, and research ethics
- guidance for English‑as‑a‑second‑language authors
- peer review — writing reviews and responding to reviewers
- conference abstracts, slides, delivery, and posters
- workplace, public/media, and career communication

The organizing idea throughout is **writing/editing funnel** — work from the
largest scale to the smallest (document → paragraph → sentence → word → punctuation) —
and the **CPR** editing pass: **C**oncision, **P**recision, **R**evision.

## How it's built

The skill uses **progressive disclosure**: a lean `SKILL.md` router that loads when
relevant, plus topic reference files that load only for the matching task.

```
scientific-writing/
├── SKILL.md                         # router + core method
└── references/
    ├── pre-writing.md               # motivation, brainstorming, outlining, first draft
    ├── publishing-process.md        # should you publish, target journal, proofs, marketing
    ├── paper-structure.md           # title, abstract, intro/methods/results/discussion/conclusion
    ├── prose-craft.md               # paragraphs, sentences, words
    ├── revision.md                  # the editing funnel, CPR, précis
    ├── figures-citations.md         # figures, tables, equations, citations
    ├── authorship-ethics.md         # authorship order, plagiarism, misconduct
    ├── esl-guidance.md              # writing scientific English as a non-native speaker
    ├── peer-review.md               # writing reviews + responding to reviewers
    ├── presentations.md             # abstracts, slides, delivery, posters
    ├── career-communication.md      # memos, CV, email, media, growing as a communicator
    └── word-usage.md                # word tables, punctuation, commonly misused terms
```

## Installation

Claude Code discovers skills in `~/.claude/skills/`. Clone this repo straight into it:

```bash
git clone https://github.com/<you>/scientific-writing.git ~/.claude/skills/scientific-writing
```

Then start (or restart) Claude Code and run `/skills` to confirm it's listed. The
`README.md`, `LICENSE`, and `.gitignore` at the repo root are ignored by Claude — only
`SKILL.md` and `references/` matter.

## Usage

You don't invoke the skill by name. Just work on your writing and Claude pulls the
relevant guidance in. For example:

- *"Tighten this paragraph and cut the passive voice."*
- *"Is this abstract specific enough, and is it under 250 words?"*
- *"Help me write a response to reviewer 2 — they think our methods are unclear."*
- *"Draft a peer review for this manuscript."*
- *"My intro doesn't flow — fix the structure first."*

## License

The skill files (Markdown written for this repository) are released under the
**MIT License** — see [`LICENSE`](LICENSE).

## Contributing

Issues and PRs welcome — especially clearer rewrites, better routing in `SKILL.md`, or
fixes where a reference file drifts from the book's intent. Keep examples short and keep
attribution intact.
