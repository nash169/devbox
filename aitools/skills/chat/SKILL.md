---
name: chat
description: Use ONLY when the user invokes /chat, asks to enter chat mode, resume, search, or branch from a saved chat transcript, or start a new chat file.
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
- A branched chat does not copy its parent's assets: link them where they are, relative to the chat file (`assets/<parent chat>/...`).
- Short code that belongs in the answer stays inline in a code block; save it as an asset only when it is meant to be run or reused as a file.

The user may drop documents (a paper, notes, data) directly into `assets/`, outside any chat subfolder, to discuss them in a chat. These dropped files, ignoring hidden ones such as `.DS_Store`, belong to no chat yet:

- When starting or resuming a chat, list them. If any exist, mention them in one line in the terminal.
- As soon as the chat discusses one, because the user names it, refers to it ("the paper"), or a question is about it, move it into the active chat's subfolder, creating the subfolder if needed. Keep its file name; if that name is taken there, add a suffix instead of overwriting.
- Move only the files the chat discusses, and leave the others for later chats. If it is unclear which dropped file the user means, ask before moving anything.
- Link the moved file from the first answer that discusses it, like any other asset, and say in the terminal reply what was moved where.
- Never move files out of another chat's subfolder: link them where they are.

## Activation

When the user invokes `/chat` or asks for chat mode, offer exactly three paths:

1. **Resume an existing chat**: search the chat folder and append to a selected transcript.
2. **Start a new chat**: create a fresh transcript.
3. **Branch from an existing chat**: start a new transcript that continues a selected chat from one of its turns, linking to it instead of copying it.

Use the question tool when available. If the user already gave an obvious intent, format, or search query, proceed with it and only ask for what is missing.

## Start a New Chat

1. Ask for the format: **Org (default)** or **Markdown**, unless the user already said.
2. Get the timestamps: `date "+%Y-%m-%d_%H-%M"` for the file name, `date "+%Y-%m-%d %a %H:%M"` for the header.
3. Create the file from the template of its format (below), with an empty Summary section and the project set (see Project).
4. If the current user turn is substantive, add it as the first question, `[01]`, then write the summary.

## Resume an Existing Chat

1. Search both `*.org` and `*.md` directly in the chat folder (not in `assets/`) by file name, title, tags, project, question headings, and body text.
2. Present a short candidate list: path, title, last updated, and why it matched.
3. Ask the user to choose one before appending. It becomes the active chat file for the session.
4. Keep the file's format. Never convert an existing chat to the other format.
5. Read the Summary first to recover the chat's context, then the turns relevant to the new question. If the chat has no Summary section (older chats), add one at the first new exchange.
6. If the chat is a branch (see Branch Line), also read its parent's Summary and the turns up to the branch point, and the Summaries further up the chain when the parent is itself a branch. If the branch line is still a placeholder, resolve it first (see Branch Line). If the parent's branch-point turn has no branch note linking to this chat (branches exported from a browser chat, or older ones), add it (see Branch Note). If the parent file is missing, tell the user and leave the branch line as it is.

## Branch from an Existing Chat

A branch is a new chat that continues another one, the parent, from a chosen turn, the branch point. The branch holds only a link to the parent, never a copy of its turns.

1. Choose the parent: search and present candidates as in Resume steps 1-3. In chat mode, when the user asks to branch from here, the parent is the active chat and the branch point its last turn.
2. Ask for the branch point, the turn of the parent the branch continues from, defaulting to its last turn.
3. Create the new chat as in Start a New Chat, with these differences:
   - Format, project, and tags: take them from the parent, without asking for the format. Revise the tags as the branch finds its own topic.
   - Write the branch line between the header and the Summary (see Branch Line).
   - Numbering starts again at `[01]`, and assets go in the branch's own subfolder.
4. Read the parent's Summary and its turns up to the branch point to recover the context; read the Summaries further up the chain when the parent is itself a branch. Do not copy any of it into the branch.
5. Add a branch note to the parent's branch-point turn (see Branch Note). It is the only edit to the parent.
6. The branch becomes the active chat file.

## Branch Line

A branch records its parent in one line, placed after the header and before the Summary (in Markdown, after the H1), naming the parent's title and the branch point:

- Org: `Branched from [[file:chat_2026-05-20_09-15.org][Kalman filter derivation]] at [05].`
- Markdown: `Branched from [Kalman filter derivation](chat_2026-05-20_09-15.md) at [05].`

Link the parent's file exactly as it is named, with its own extension, whatever the branch's format. The branch line is written once and never edited, even when the parent's title changes, with one exception. Chats that are not branches have no branch line.

A branch exported from a browser chat (with the `chat-export` prompt) has a placeholder branch line until it is resolved, with `TODO` for the parent's file and turn, and a quote of the parent's question at the branch point: `Branched from [[file:TODO][Explain function spaces]] at [TODO], after "Let's go back to the simple finite dimensional case \(P_2\). ...".` (Markdown: `Branched from [Explain function spaces](TODO) at [TODO], after "...".`). The link text is the parent's title, or `TODO` when unknown; the quote may be missing; the branch's title is `Branch - <parent title>`. The `TODO`s can also be filled in by hand. When resuming such a branch:

1. Find the parent and the branch point: the chat file holding a question that matches the quote, and that turn. Look first in the files whose title matches the link text, then in the rest of the family (the chats connected to it by branch lines), then in the whole folder. Sibling branches often share a title, but only one file holds the quoted question, since each file holds only its own turns.
2. The quoted question can sit in an ancestor of the parent named by the link text, when the branch started inside the history that parent had copied from its own parent. Link to the file that holds the question, and set the branch's title to `Branch - ` plus that file's title. Without a quote, propose the parent and turn from the first sentence of the branch's Summary.
3. Present the parent and the branch point and ask the user to confirm them. If the parent is not exported yet, leave the placeholder as it is.
4. Replace the placeholder with the branch line above, linking the parent's file with its title as the link text and dropping the quote. This is the only edit to a branch line.
5. Add the branch note to the parent (see Branch Note).

## Branch Note

The parent links back to each branch with a branch note: one line at the end of the branch-point turn, after its answer and before the next question (in Markdown, before the `---` rule), with a blank line before it, linking the branch's file with the branch's title as the link text:

- Org: `→ Branched to [[file:chat_2026-11-17_10-05.org][Square-root Kalman filter]]`
- Markdown: `→ Branched to [Square-root Kalman filter](chat_2026-11-17_10-05.md)`

- Several branches from the same turn get one line each, in the order they were created, with no blank lines between them.
- Write it in the parent's format, linking the branch's file exactly as it is named. Leave the parent's `updated` field, Summary, and title alone: `updated` records the last turn, and branch notes do not change it.
- Never remove a branch note or touch the answer around it. The only later edit is its link text: whenever the branch's title changes, update the link text in the parent's note to match.

## During Chat Mode

1. The terminal is the control surface; the active chat file holds the canonical answer.
2. Append each substantive user turn as a question heading `[NN] <question>`, numbered from `[01]` with two digits. Use the user's wording; for a long paste, use a concise heading and summarize the paste in one line (e.g. `[paste of raw/foo.md]`) instead of duplicating it.
3. Write the full answer directly below its question heading: prose, code, math, tables, and diagrams in full, no tool-call narration. No `User`/`Assistant` labels.
4. Keep the outline to the Summary and the questions: inside answers, use bold labels instead of headings.
5. Bump the `updated` field on every append, and update the Summary (see below).
6. Keep the terminal reply brief: say the answer was written and name the active chat file, unless the user asks for the full answer in the terminal too.
7. Search earlier chats in the folder when they can add context. Link a prior chat when the answer relies on, continues, or corrects it, using the link syntax of the active file's format.

## Append-Only

Never edit a prior turn. If an earlier answer was wrong, correct it in a new turn so the transcript shows the conversation as it happened. The only routine edits to existing content are the title, tags, project, and `updated` fields, the Summary section, and branch notes added to the end of a branch-point turn (see Branch Note); the branch line is never edited.

## Title and Tags

- After each substantive exchange, infer a concise title from the actual topic. If the title is still generic (`Chat <date>`), update it. If the choice is a matter of taste, propose one to three titles and ask before changing it. When the title of a branch changes, update the link text of its branch note in the parent.
- After the first substantive exchange, add a few topical tags. Use lowercase `snake_case` (Org tags cannot contain `-`), specific and durable, e.g. `measure_theory`, `kalman_filter`. Do not add a `chat` tag. Leave tags empty while the topic is unclear.

## Project

The project field links a chat to the project it belongs to, so the `report` skill can find the chats of a project. It holds one project name, not a topic: keep topics in the tags.

- When creating a chat, run `git rev-parse --show-toplevel`. Inside a git repository, set the project to the basename of the root, written exactly (`code-sandbox`, not `code_sandbox`). Outside one, leave it empty.
- If the user names a project, use that name instead.
- If the field is empty but the chat turns out to be about one specific project, propose setting it in one line, naming the project; set it only after the user agrees.
- Leave it empty for chats that belong to no project, such as general theory questions.

## Summary

Every chat starts with a Summary section, before `[01]`, that recaps the whole chat so far, so the user (or a later session) can see what it covers without reading every turn.

- After each substantive exchange, rewrite the Summary so it reflects the chat as it now stands. It is the only part of the transcript rewritten in place; it summarizes the turns but never replaces them.
- Content: one or two sentences on what the chat is about, then a few bullets with the main questions and conclusions, citing the turns (`[03]`, `[07]-[09]`), key results or decisions, and open questions or next steps when there are any. When a later turn corrects an earlier one, state the corrected result.
- In a branch, open the first sentence with what the branch builds on, citing the parent's turns (e.g. continues from the derivation in the parent, [03]-[05], which gave the update equation), so the branch can be read on its own.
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
#+project: code-sandbox
#+created: [2026-05-27 Wed 14:32]
#+updated: [2026-05-27 Wed 14:32]

* Summary
<recap of the whole chat>

* [01] <question>
<answer>

* [02] <next question>
<answer>
```

- `#+title` is the title: no extra title heading. The Summary and the questions are top-level `*` headings, with nothing between them. In a branch, the branch line goes on its own line between the header and `* Summary`, with a blank line on each side.
- Tags: `#+filetags: :measure_theory:kalman_filter:`. Project: `#+project: code-sandbox`, or `#+project:` with no value when empty. Dates use inactive timestamps `[...]`, so chats never show up in the agenda.
- Write answers in native Org, never in Markdown:
  - bold `*text*`, italic `/text/`, code `~code~`, literal `=text=`
  - lists with `-` or `1.`; a line may start with bold text (`*Bold label*`, no space before it), but never with `* ` (a star and a space start a heading)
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
project: code-sandbox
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

- Keep the H1 identical to `title`. The Summary and the questions are H2 headings, with exactly one `---` rule before each question heading. In a branch, the branch line goes on its own line between the H1 and `## Summary`, with a blank line on each side.
- Tags: `tags: [measure_theory, kalman_filter]`. Project: `project: code-sandbox`, or `project:` with no value when empty.
- Write answers in plain CommonMark/GitHub Markdown, without tool-specific syntax:
  - math (see Math above) as `$...$` inline and `$$...$$` display, with `aligned` inside `$$` for alignment
  - code and diagrams in fenced blocks (```` ```python ````, ```` ```mermaid ````)
  - callouts as a blockquote starting with a bold label (`> **Note:** ...`), not `> [!note]`
  - links as relative Markdown links, `[Chat title](chat_2026-05-20_09-15.md)`, never `[[wikilinks]]`
