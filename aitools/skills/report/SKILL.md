---
name: report
description: Keep the project's report.tex, a LaTeX record of the theory behind a project (derivations, modelling and method choices, algorithm designs) with references to where it is implemented in the code. Use when the user invokes /report or asks to update the report, and when a substantive theoretical discussion settles during project work, to propose recording it.
disable-model-invocation: false
---

# Report

`report.tex`, in the project root, is the theory log of the project: the important theoretical discussions and explanations, written up as a coherent technical document with dated working-session sections and references to the code where each piece of theory ended up. Git is the code log: do not record code changes for their own sake.

## Before Writing

1. Find the project root with `git rev-parse --show-toplevel`; outside a git repository, use the working directory.
2. Read `CLAUDE.md` and `AGENTS.md` in the root, when present, and follow them: the project's goals, scope, terminology, and notation shape what goes into the report and how it is written. If they give instructions about the report, those take precedence over this skill.
3. Read the existing `report.tex` before editing it: in full, or its section structure plus the sections concerned when it is long.
4. Look for saved chats of this project (from the `chat` skill) in `~/chats`: the `*.org` and `*.md` files directly in the folder whose project field (`#+project:` in Org, `project:` in the Markdown front matter) equals the basename of the project root. Read their Summaries, then only the turns relevant to the sections you are writing. When chats conflict, the later turn or chat wins. Use them as source material under the same rule as the session: record only what was settled there, and do not cite or mention the chats in `report.tex`. If `~/chats` does not exist, skip this step.

## When to Update

- **On request** (`/report`, "update the report"): record the session's settled discussions that the report does not cover yet, or what the user names.
- **Proactively**: when a substantive theoretical discussion settles (a derivation, a modelling or method choice, an algorithm design, a proof or argument, an explanation of an observed behaviour), propose in one line to record it and name the section it would go to. Write only after the user agrees. Propose at most once per discussion, and never for routine coding, debugging, tooling, or questions without lasting value.
- Record only what was actually discussed or derived. Present open points as open, never as settled.

## What to Write

- Organize the report as a research log: each top-level section records a particular working session. Give it a descriptive topic title; use subsections for topics within that session. A later session can revisit a topic in its own dated section.
- Immediately below every section heading (and any label), show only the session date, for example `\noindent\textit{6 October 2026}\par\medskip`, without a prefix such as "Original report date". Use a literal date in day-month-year form, not `\today`, so rebuilding does not change it. Subsections belong to their parent session and do not need repeated dates.
- Use the original session date supplied by the user or source material; use the current session date for new work. If an imported session date is unknown, mark it with `\todo{Confirm session date}` rather than guessing. Preserve the original date when editing an existing section.
- Record later developments in the corresponding session section and cross-reference earlier work as needed. Existing sections may still be corrected or revised in place; Git keeps their previous versions.
- For each topic, cover what applies: the problem and why it matters; the theory (definitions, assumptions, the derivation steps that matter, results); the decision and its reasons, with the alternatives considered; where it is implemented; open questions and limitations.
- Write a self-contained document for a reader who did not see the conversation: complete sentences, symbols defined on first use, notation consistent across the whole report (add a Notation section once the symbols pile up). Never write it as a transcript ("we discussed", "the user asked").
- Mark gaps and unverified steps with `\todo{...}` (from `todonotes`, loaded by `basic`) instead of filling them with guesses.
- Cite the papers or books a discussion relied on with `\cite`, keeping the entries in `refs.bib` in the root (the `zotero` skill can find them in the user's library).

## Code References

Keep the report focused on theory. Do not include source-code snippets, executable examples, shell commands, or API-usage walkthroughs. Explain methods with prose and mathematics. Refer to code only when the location helps connect relevant theory to its implementation, and keep those references brief.

Use `\coderef{<path>}{<symbol>}{<commit>}`, defined in the preamble, for these references:

- `<path>`: relative to the project root, e.g. `src/filters/kalman.py`.
- `<symbol>`: the function, class, or method, e.g. `KalmanFilter.update`.
- `<commit>`: the short hash of the commit that implemented it, from `git log -n 1 --format=%h -- <path>` once it is committed. If it is not committed yet, write `uncommitted` and fill in the hash at a later update.

Place the reference where the theory meets the code, e.g. "The update step (\cref{eq:kalman-update}) is implemented in \coderef{src/filters/kalman.py}{KalmanFilter.update}{a1b2c3d}." When the algorithm itself is a theoretical result, describe its mathematical steps in prose, equations, or mathematical pseudocode with `algorithm2e` (`\usepackage{algorithms}`), without programming-language or API details. On every update, check that the paths and symbols referenced by the sections you touch still exist; fix references to moved or renamed code.

## New Report

When `report.tex` does not exist, create it from this template:

```latex
\documentclass{article}
\usepackage{basic}            % before math: cleveref must load after hyperref
\usepackage[nonumber]{math}   % only equations with a \label are numbered
% \usepackage{algorithms}     % algorithm2e, for algorithm blocks
% \usepackage{figures}
% \usepackage{tables}

\newcommand{\coderef}[3]{\path{#1}, \path{#2} (commit \texttt{#3})}

\title{<Project name>: Report}
\author{}
\date{\today}

\begin{document}
\maketitle
\tableofcontents

\section{<Session topic>}
\noindent\textit{<Day Month Year>}\par\medskip

<The settled theory from this working session, with subsections as needed.>

% One dated section per working session.

% \bibliographystyle{plain}
% \bibliography{refs}
\end{document}
```

- Use the macros of the user's `math` style, which loads `physics` (e.g. `\R`, `\N`, `\vb{x}`, `\pdv{f}{x}`, `\qty(x)`, `\abs{x}`, `\norm{x}`), and write display math as `\[ ... \]`; add `\label{eq:...}` to equations you refer to and refer with `\cref`.
- Uncomment `algorithms`, `figures`, or `tables` only when the report needs them.
- In text, including the title, escape LaTeX's special characters: `\_`, `\%`, `\&`, `\#`. File paths and code symbols go through `\coderef` or `\path`, which handle them.

## Build

After each update, build from the project root with `latexmk -interaction=nonstopmode report.tex < /dev/null` (the user's latexmk configuration puts the output in `build/` and finds the styles; without nonstop mode, LaTeX stops at the first error and waits for input). Fix the errors your edit introduced and report the outcome in one line. If LaTeX is not available, say so instead of skipping silently. Do not commit `report.tex` unless the user asks.
