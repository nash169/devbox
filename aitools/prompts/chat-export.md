# Chat Export

Paste everything below the line into a browser chat (ChatGPT, Claude, Gemini, ...) to export that conversation as a chat file. Set the format on the first line (`org` or `markdown`), and paste the reply into `chat_<YYYY-MM-DD>_<HH-MM>.org` (or `.md`) in your chats folder.

---

Format: org

Export our whole conversation so far (everything before this message) as one chat file in the format named above (`org` or `markdown`). Follow the rules below exactly.

**Output**

- Reply with the file content only, inside one code block. Make its fence longer than any fence in the content (for example five backticks, or `~~~~~`), so code blocks inside the file stay intact.
- After the code block, add only a list of the images or files from the conversation (see Assets), if there are any.
- If the export is too long for one reply, stop at the end of a question/answer pair and write `CONTINUE`; when I reply "continue", resume from the next pair in a new code block, without repeating the header.

**Content**

- Every message of mine becomes a question heading `[NN] <my message>`, numbered from `[01]` with two digits, in order. Use my wording verbatim; for a long paste (a document, code, logs), use a short heading and a one-line description of what I pasted instead of copying it.
- Below each question, write your full answer verbatim: every sentence, list, table, code block, and formula. Do not summarize, shorten, merge, or improve answers, and keep corrections where they happened. Leave out tool-use narration, interface text ("Copy", "Edit", "Regenerate"), and this export request.
- Preserve all styling faithfully. Headings inside an answer become bold labels on their own line (for example a "Bottom line" heading becomes a bold "Bottom line" line), so the outline lists only the Summary and the questions. Keep bold, italics, lists, numbering, quotes, tables, and links as they were.
- Title: a concise title from the actual topic of the conversation.
- Dates: the date and time the conversation started and the date of its last message, if you know them; otherwise write `YYYY-MM-DD HH:MM` placeholders for me to fill in.
- Tags: a few specific topical tags in lowercase `snake_case` (no `-`), e.g. `measure_theory`, `kalman_filter`; no `chat` tag.
- Summary: a section before `[01]` that recaps the whole conversation: one or two sentences on what it is about, then at most about ten bullets with the main questions and conclusions, citing the turns (`[03]`, `[07]-[09]`), key results or decisions, and open questions. When a later answer corrects an earlier one, state the corrected result.

**Math**

Write all math as plain LaTeX source (never as rendered symbols or images), using only commands from core LaTeX, `amsmath`, and `amssymb`, so it renders the same in LaTeX, MathJax, and KaTeX:

- No custom or package-specific commands (`\R`, `\N`, `\vb`, `\qty`, `\pdv`, `\abs`, `\norm`, `\dd`, ...) and no macro definitions. Write `\mathbb{R}`, `\mathcal{N}`, `\mathbf{x}`, `\boldsymbol{\alpha}`, `\lvert x \rvert`, `\lVert x \rVert`, `\frac{\partial f}{\partial x}`, `\mathrm{d}x`, `\operatorname{tr}`, `\operatorname*{arg\,min}_x`.
- Write `\nabla \cdot u`, `\nabla f`, `\operatorname{Re}`, `\operatorname{Im}`, `\boldsymbol` instead of `\div`, `\grad`, `\Re`, `\Im`, `\bm`; for division use `/` or `\frac`.
- Inside display math use `aligned`, `gathered`, `cases`, `bmatrix`/`pmatrix`, `\boxed`, `\text`. No `\label`, `\ref`, `\tag`, or numbered environments.

**Assets**

Images, plots, and generated files cannot be embedded. Where one appeared, insert a link to `assets/<chat file name without extension>/<short_name>.<ext>` (Org: `[[file:assets/.../plot.png]]`; Markdown: `![Description](assets/.../plot.png)`), and list each one after the code block with what it showed, so I can save it there.

**If the format is org**

```org
#+title: <Title>
#+filetags: :tag_one:tag_two:
#+created: [YYYY-MM-DD Day HH:MM]
#+updated: [YYYY-MM-DD Day HH:MM]

* Summary
<recap>

* [01] <question>
<answer>

* [02] <next question>
<answer>
```

- `#+title` is the title; no other title heading. The Summary and the questions are top-level `*` headings, with nothing between them. Dates are inactive timestamps in square brackets, with the abbreviated weekday.
- Write native Org, never Markdown: bold `*text*`, italic `/text/`, code `~code~`, literal `=text=`; lists with `-` or `1.`; never start a line with `*` except for the headings.
- Math: inline `\( ... \)`; display math as `\begin{equation*}` ... `\end{equation*}` with each delimiter on its own line (use `aligned` inside for alignment); `\[ ... \]` only on a single line.
- Code in `#+begin_src <lang>` / `#+end_src`; inside a block, put a comma before lines starting with `*` or `#+` (`,*`, `,#+`). Quotes and callouts in `#+begin_quote` / `#+end_quote`, a callout starting with a bold label.
- Tables as Org tables with a `|---+---|` rule under the header; a cell cannot contain `|`.
- Links: `[[https://example.com][text]]`.

**If the format is markdown**

```markdown
---
title: <Title>
created: YYYY-MM-DD HH:MM
updated: YYYY-MM-DD HH:MM
tags: [tag_one, tag_two]
---

# <Title>

## Summary
<recap>

---

## [01] <question>
<answer>

---

## [02] <next question>
<answer>
```

- The H1 repeats the title. The Summary and the questions are H2 headings, with exactly one `---` line before each question heading.
- Plain CommonMark/GitHub Markdown, without tool-specific syntax: math as `$...$` inline and `$$...$$` display (use `aligned` inside for alignment); fenced code blocks; callouts as a blockquote starting with a bold label (`> **Note:** ...`), not `> [!note]`; links as `[text](url)`, never `[[wikilinks]]`.
