---
name: zotero
description: Find a paper in the user's Zotero library and read its PDF. Use when the user asks to read, summarize, or discuss a paper from their Zotero library, or refers to a paper in their library by title, author, or year.
disable-model-invocation: false
---

# Zotero

The user's Zotero library is mounted read-only at `~/Zotero`.
Never write to it, and never open `zotero.sqlite` directly: Zotero locks it while running.

## Find the paper

Search with the script bundled in this skill's directory, using distinctive words from the user's request (author surnames, title words, year, DOI, arXiv ID, tag):

```sh
python3 <skill-dir>/scripts/zotero_search.py vaswani attention 2017
```

Every term must match; matching ignores case and accents.
Results are numbered, best title matches first, each with its PDF paths.
If the library is somewhere else, add `--data-dir <path>`.

- No matches: retry with fewer or different terms (e.g. only the first author's surname, or one title word) before telling the user.
- One match: use it.
- Several matches: if one clearly fits the request, use it; otherwise show the numbered list (author, year, title) and ask the user which one to read.

## Read the PDF

Read the printed PDF path with your file-reading tool.
Read long papers in page ranges rather than all at once.

- `PDF: none`: the item has no PDF attachment; tell the user.
- `(file not found)`: the PDF isn't on this computer, usually because Zotero downloads files on demand; ask the user to open it once in Zotero.
- Several PDFs: prefer the main article over supplementary material unless the user asks otherwise.
