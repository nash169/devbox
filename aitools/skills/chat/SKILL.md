---
name: chat
description: Use ONLY when the user invokes /chat, asks to enter chat mode, resume or search a saved chat transcript, or start a new chat file.
disable-model-invocation: true
---

# Chat Mode

Save an explicit chat session as a transcript file, in Org (`.org`) or Markdown (`.md`), so the user can read it in any editor or viewer. Chat transcripts are opt-in: outside chat mode, answer normally in the terminal and never create or append a chat file.

## Chat folder

All chats live flat in one folder, shared by every project:

- The folder is `~/chats`, mounted into the sandbox (a host directory or a named volume).
- If the folder does not exist, the mount is missing: tell the user and ask before creating it.
- File name: `chat_<YYYY-MM-DD>_<HH-MM>.org` or `.md`, from the session start time (`date "+%Y-%m-%d_%H-%M"`). One file per session.

## Assets

Every file an answer creates or refers to, such as generated images and plots, code snippets saved as files, data, or PDFs, goes under the `assets` subfolder of the chat folder, never elsewhere:

- Use one subfolder per chat, named after the chat file without its extension: `assets/chat_2026-05-27_14-32/`. Create it when the first asset is needed.
- Give files short descriptive names (`kalman_gain.png`, `ekf_step.py`). Never overwrite an asset of an earlier turn; save a new version under a new name.
- Link assets from the answer with paths relative to the chat file (`assets/chat_2026-05-27_14-32/kalman_gain.png`), never absolute ones: the chat folder has a different path inside and outside the sandbox.
- Org: show an image with `#+attr_org: :width 600` on the line above `[[file:assets/.../kalman_gain.png]]`; link other files as `[[file:assets/.../ekf_step.py][ekf_step.py]]`.
- Markdown: show an image with `![Kalman gain](assets/.../kalman_gain.png)`; link other files as `[ekf_step.py](assets/.../ekf_step.py)`.
- Short code that belongs in the answer stays inline in a code block; save it as an asset only when it is meant to be run or reused as a file.

## Activation

When the user invokes `/chat` or asks for chat mode, offer exactly two paths:

1. **Resume an existing chat**: search the chat folder and append to a selected transcript.
2. **Start a new chat**: create a fresh transcript.

Use the question tool when available. If the user already gave an obvious intent, format, or search query, proceed with it and only ask for what is missing.

## Start a New Chat

1. Ask for the format: **Org (default)** or **Markdown**, unless the user already said.
2. Get the timestamps: `date "+%Y-%m-%d_%H-%M"` for the file name, `date "+%Y-%m-%d %a %H:%M"` for the header.
3. Create the file from the template of its format (below), with an empty Summary section.
4. If the current user turn is substantive, add it as the first question, `[01]`, then write the summary.

## Resume an Existing Chat

1. Search both `*.org` and `*.md` directly in the chat folder (not in `assets/`) by file name, title, tags, question headings, and body text.
2. Present a short candidate list: path, title, last updated, and why it matched.
3. Ask the user to choose one before appending. It becomes the active chat file for the session.
4. Keep the file's format. Never convert an existing chat to the other format.
5. Read the Summary first to recover the chat's context, then the turns relevant to the new question. If the chat has no Summary section (older chats), add one at the first new exchange.

## During Chat Mode

1. The terminal is the control surface; the active chat file holds the canonical answer.
2. Append each substantive user turn as a question heading `[NN] <question>`, numbered from `[01]` with two digits. Use the user's wording; for a long paste, use a concise heading and summarize the paste in one line (e.g. `[paste of raw/foo.md]`) instead of duplicating it.
3. Write the full answer directly below its question heading: prose, code, math, tables, and diagrams in full, no tool-call narration. No `User`/`Assistant` labels.
4. Keep the outline to the Summary and the questions: inside answers, use bold labels instead of headings.
5. Bump the `updated` field on every append, and update the Summary (see below).
6. Keep the terminal reply brief: say the answer was written and name the active chat file, unless the user asks for the full answer in the terminal too.
7. Search earlier chats in the folder when they can add context. Link a prior chat when the answer relies on, continues, or corrects it, using the link syntax of the active file's format.

## Append-Only

Never edit a prior turn. If an earlier answer was wrong, correct it in a new turn so the transcript shows the conversation as it happened. The only routine edits to existing content are the title, tags, and `updated` fields, and the Summary section.

## Title and Tags

- After each substantive exchange, infer a concise title from the actual topic. If the title is still generic (`Chat <date>`), update it. If the choice is a matter of taste, propose one to three titles and ask before changing it.
- After the first substantive exchange, add a few topical tags. Use lowercase `snake_case` (Org tags cannot contain `-`), specific and durable, e.g. `measure_theory`, `kalman_filter`. Do not add a `chat` tag. Leave tags empty while the topic is unclear.

## Summary

Every chat starts with a Summary section, before `[01]`, that recaps the whole chat so far, so the user (or a later session) can see what it covers without reading every turn.

- After each substantive exchange, rewrite the Summary so it reflects the chat as it now stands. It is the only part of the transcript rewritten in place; it summarizes the turns but never replaces them.
- Content: one or two sentences on what the chat is about, then a few bullets with the main questions and conclusions, citing the turns (`[03]`, `[07]-[09]`), key results or decisions, and open questions or next steps when there are any. When a later turn corrects an earlier one, state the corrected result.
- Keep it short, at most about ten bullets: as the chat grows, condense older points instead of adding a bullet per turn.
- Write it in the file's format, like an answer (inline math allowed, no headings inside it).
- Leave it empty until the first substantive exchange.

## Math

Write math in plain, standard LaTeX that renders the same everywhere (LaTeX previews and pdflatex, MathJax, KaTeX), so a chat still displays correctly when it is converted between Org and Markdown. Do not assume any local macros or packages:

- Use only commands from core LaTeX, `amsmath`, and `amssymb`. Never use custom shortcuts or package-specific commands such as `\R`, `\N`, `\vb`, `\qty`, `\pdv`, `\abs`, `\norm`, or `\dd`, and never define macros (`\newcommand`, `\def`, `\DeclareMathOperator`) in a chat.
- Spell them out instead: `\mathbb{R}`, `\mathcal{N}`, `\mathbf{x}` or `\boldsymbol{\alpha}`, `\lvert x \rvert`, `\lVert x \rVert`, `\frac{\partial f}{\partial x}`, `\mathrm{d}x`, `\operatorname{tr}`, `\operatorname*{arg\,min}_x`.
- Avoid commands that packages commonly redefine: write `\nabla \cdot u` and `\nabla f` (not `\div`, `\grad`), `\operatorname{Re}` and `\operatorname{Im}` (not `\Re`, `\Im`), `\boldsymbol` (not `\bm`); for division use `/` or `\frac`.
- Inside display math, use `aligned`, `gathered`, `cases`, `bmatrix`/`pmatrix`, `\boxed`, and `\text`. No `\label`, `\ref`, `\tag`, or numbered environments.

## Org Format

Template:

```org
#+title: Chat 2026-05-27 Wed 14:32
#+filetags:
#+created: [2026-05-27 Wed 14:32]
#+updated: [2026-05-27 Wed 14:32]

* Summary
<recap of the whole chat>

* [01] <question>
<answer>

* [02] <next question>
<answer>
```

- `#+title` is the title: no extra title heading. The Summary and the questions are top-level `*` headings, with nothing between them.
- Tags: `#+filetags: :measure_theory:kalman_filter:`. Dates use inactive timestamps `[...]`, so chats never show up in the agenda.
- Write answers in native Org, never in Markdown:
  - bold `*text*`, italic `/text/`, code `~code~`, literal `=text=`
  - lists with `-` or `1.`; never start a line with `*` (it would become a heading)
  - math (see Math above) as `\( ... \)` inline; display math on several lines as `\begin{equation*}` ... `\end{equation*}`, each delimiter on its own line, with `aligned` inside it for alignment. Use `\[ ... \]` only on a single line: Org ends a `\[` fragment at any line that looks like a list item (`+`, `- x`, `1.`) or starts with `\begin`
  - code in `#+begin_src <lang>` / `#+end_src`; inside a block, escape lines starting with `*` or `#+` with a comma (`,*`, `,#+`)
  - diagrams in `#+begin_src mermaid`; callouts as a `#+begin_quote` block starting with a bold label
  - tables as Org tables, with a `|---+---|` rule under the header; `|` cannot appear inside a cell
  - links: `[[file:chat_2026-05-20_09-15.org][Chat title]]`, `[[https://example.com][text]]`

## Markdown Format

Template:

```markdown
---
title: Chat 2026-05-27 Wed 14:32
created: 2026-05-27 14:32
updated: 2026-05-27 14:32
tags: []
---

# Chat 2026-05-27 Wed 14:32

## Summary
<recap of the whole chat>

---

## [01] <question>
<answer>

---

## [02] <next question>
<answer>
```

- Keep the H1 identical to `title`. The Summary and the questions are H2 headings, with exactly one `---` rule before each question heading.
- Tags: `tags: [measure_theory, kalman_filter]`.
- Write answers in plain CommonMark/GitHub Markdown, without tool-specific syntax:
  - math (see Math above) as `$...$` inline and `$$...$$` display, with `aligned` inside `$$` for alignment
  - code and diagrams in fenced blocks (```` ```python ````, ```` ```mermaid ````)
  - callouts as a blockquote starting with a bold label (`> **Note:** ...`), not `> [!note]`
  - links as relative Markdown links, `[Chat title](chat_2026-05-20_09-15.md)`, never `[[wikilinks]]`
