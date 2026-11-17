# Chat Export

Paste everything below the line into a browser chat (ChatGPT, Claude, Gemini, ...) to export that conversation as a chat file. Fill in the lines at the top, copying what the browser shows (the model cannot see the chat's title or dates):

- `Format`: `org` or `markdown`.
- `Project`: optional, the name of its git repository, so the `report` skill finds the chat.
- `Title`: the chat's title in the browser's chat list, as shown (for a branch, ChatGPT shows e.g. `Branch · Explain function spaces`). Left empty, the model makes one up.
- `Created`: the date and time shown at the start of the chat, in any format (e.g. `26 Aug 2026, 11:01`).
- `Updated`: the date and time shown above the last message, in any format.
- `Branch start`: only for a branch (a chat continued from another one, which carries a copy of the parent's messages), the opening words of the first question you asked in the branch. Leave it empty otherwise.

The reply names the file (`chat_<YYYY-MM-DD>_<HH-MM>.org` or `.md`, from `Created`) and, where the browser chat can create files, attaches it under that name; otherwise paste the code block into a file of that name in your chats folder.

With `Branch start` filled in, the chat is exported as a branch: only the messages from that question on, titled `Branch - <parent title>`, with a placeholder branch line. Once the parent is exported too, resume the branch with `/chat`: it fills in the branch line with the parent's file and links the parent back to the branch.

---

Format: org
Project:
Title:
Created:
Updated:
Branch start:

Export our whole conversation so far (everything before this message; for a branch, see Branch) as one chat file in the format named above (`org` or `markdown`). Follow the rules below exactly. The lines above are filled in by me from what my browser shows, which you cannot see: wherever a line has a value, use it.

**Output**

- Before the code block, write only the file name on its own line, `chat_<YYYY-MM-DD>_<HH-MM>.org` (or `.md`), from the date and time given under Created (e.g. `Created: 1 Sep 2026, 10:54` gives `chat_2026-09-01_10-54.org`), and the incompleteness warning, if needed (see Completeness). Before replying, check that the file name and the `created` and `updated` fields use the values given above. If you can create downloadable files, also attach the file under that name.
- Put the file content inside one code block. Make its fence longer than any fence in the content (for example five backticks, or `~~~~~`), so code blocks inside the file stay intact.
- After the code block, add only a list of the images or files from the conversation (see Assets), if there are any.
- If the export is too long for one reply, stop at the end of a question/answer pair and write `CONTINUE`; when I reply "continue", resume from the next pair in a new code block, without repeating the header.

**Branch**

If a value is given under Branch start, this conversation is a branch: it begins with a copy of another conversation, the parent, and continues it from my message that starts with those words.

- Export only the messages from that message on, numbering my messages from `[01]` again. The earlier messages belong to the parent and are exported with it: do not copy them.
- Branch line: one line between the header and the Summary, in the form the format section shows, with `TODO` for what you cannot know: the parent's file name and its turn number. Use the parent title (see Title in Content) as the link text, or `TODO` if no title is given. End it with `, after "<my last message before the branch start>".`, quoting that message as its question heading in the parent would read (my wording, with math in delimiters), so that the turn can be found later; if you cannot see that message, end the line at `[TODO].`
- Title: as in Content.
- If no message of mine starts with the given words, stop and tell me instead of exporting.
- Without a value under Branch start, write no branch line, even if the conversation refers to an earlier chat.

**Completeness**

Export every message, starting from the first one of the conversation (for a branch, from the Branch start message). If you cannot see the conversation from its start, for example because earlier messages are no longer in your context:

- Before the code block, warn me in one line, quoting the opening words of the first message you can see.
- In the file, write one line between the header and the Summary (after the branch line, if any): `Incomplete export: the messages before [01] were not available.`
- Keep the Summary about the content you export; do not mention the export there.

**Content**

- Every message of mine becomes a question heading `[NN] <my message>`, numbered from `[01]` with two digits, in order. Use my wording verbatim, but put any math I typed in the format's inline math delimiters and fix its LaTeX so that it renders (e.g. `p^TK^-1p` becomes `\(p^\top K^{-1}p\)` in Org, `\mathcal{F}_SOS` becomes `\(\mathcal{F}_{\mathrm{SOS}}\)`), without changing the words; for a long paste (a document, code, logs), use a short heading and a one-line description of what I pasted instead of copying it.
- Below each question, write your full answer verbatim: every sentence, list, table, code block, and formula. Do not summarize, shorten, merge, or improve answers, and keep corrections where they happened. Leave out tool-use narration, interface text ("Copy", "Edit", "Regenerate"), and this export request.
- Preserve all styling faithfully. Headings inside an answer become bold labels on their own line (for example a "Bottom line" heading becomes a bold "Bottom line" line), so the outline lists only the Summary and the questions. Keep bold, italics, lists, numbering, quotes, tables, and links as they were.
- Title: for a branch, `Branch - <parent title>`. If a title is given above, write each `Branch · ` in it as `Branch - ` (`Branch · Explain function spaces` gives `Branch - Explain function spaces`; a branch of a branch, `Branch · Branch · Explain function spaces`, gives `Branch - Branch - Explain function spaces`), and add `Branch - ` in front if it has none; the parent title is then this title without its first `Branch - `. If no title is given, use `Branch - ` and a concise title from the topic. Otherwise, the title given above, copied exactly, or a concise title from the topic if none is given.
- Dates: `created` from the date and time given above under Created, `updated` from those under Updated, rewritten in the template's format, with the weekday computed from the date in Org. If one is not given, write the template's placeholders (`YYYY-MM-DD Day HH:MM` in Org, `YYYY-MM-DD HH:MM` in Markdown), also in the file name. Never use today's date, and never guess a date or time.
- Project: the project named above, copied exactly; leave the field empty if none is named. Never infer one.
- Tags: a few specific topical tags in lowercase `snake_case` (no `-`), e.g. `measure_theory`, `kalman_filter`; no `chat` tag.
- Summary: a section before `[01]` that recaps the whole conversation: one or two sentences on what it is about, then at most about ten bullets with the main questions and conclusions, citing the turns (`[03]`, `[07]-[09]`), key results or decisions, and open questions. When a later answer corrects an earlier one, state the corrected result. For a branch, open the first sentence with what it builds on from the parent's messages before the branch start (e.g. continues from the reflected diffusion in coefficient coordinates), without citing the parent's turn numbers.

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
#+project: <project>
#+created: [YYYY-MM-DD Day HH:MM]
#+updated: [YYYY-MM-DD Day HH:MM]

* Summary
<recap>

* [01] <question>
<answer>

* [02] <next question>
<answer>
```

- `#+title` is the title; no other title heading. The Summary and the questions are top-level `*` headings, with nothing between them. A branch line goes on its own line between the header and `* Summary`, with a blank line on each side, as `Branched from [[file:TODO][Explain function spaces]] at [TODO], after "Let's go back to the simple finite dimensional case \(P_2\). Can I sample from the conditioned measure by establishing a diffusion process in function space?".` Dates are inactive timestamps in square brackets, with the abbreviated weekday.
- Write native Org, never Markdown: bold `*text*`, italic `/text/`, code `~code~`, literal `=text=`; lists with `-` or `1.`. A line may start with bold text, `*Bold label*`, at the beginning of the line with no space before it: only a `*` followed by a space starts a heading, so never start any other line with `* `.
- Math: inline `\( ... \)`; display math as `\begin{equation*}` ... `\end{equation*}` with each delimiter on its own line (use `aligned` inside for alignment); `\[ ... \]` only on a single line.
- Code in `#+begin_src <lang>` / `#+end_src`; inside a block, put a comma before lines starting with `*` or `#+` (`,*`, `,#+`). Quotes and callouts in `#+begin_quote` / `#+end_quote`, a callout starting with a bold label.
- Tables as Org tables with a `|---+---|` rule under the header; a cell cannot contain `|`.
- Links: `[[https://example.com][text]]`.

**If the format is markdown**

```markdown
---
title: <Title>
project: <project>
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

- The H1 repeats the title. The Summary and the questions are H2 headings, with exactly one `---` line before each question heading. A branch line goes on its own line between the H1 and `## Summary`, with a blank line on each side, as `Branched from [Explain function spaces](TODO) at [TODO], after "Let's go back to the simple finite dimensional case $P_2$. Can I sample from the conditioned measure by establishing a diffusion process in function space?".`
- Plain CommonMark/GitHub Markdown, without tool-specific syntax: math as `$...$` inline and `$$...$$` display (use `aligned` inside for alignment); fenced code blocks; callouts as a blockquote starting with a bold label (`> **Note:** ...`), not `> [!note]`; links as `[text](url)`, never `[[wikilinks]]`.
