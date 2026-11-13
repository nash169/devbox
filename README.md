# Code Sandbox

Code Sandbox builds and runs a disposable Docker development container with optional tools such as CUDA, uv, opencode, Claude Code, Codex, Pi, Neovim, Emacs, and LaTeX.

## Requirements

- `Docker`
- `whiptail`, used by the first-run installer prompt
- `uuidgen`, used to generate container names

## Install

Install the launcher as `sandbox` and copy its bundled files into XDG paths:

```sh
./install
```

This creates:

- `~/.local/bin/sandbox`
- `~/.local/share/code-sandbox/Dockerfile`
- `~/.local/share/code-sandbox/aitools/`
- `~/.config/code-sandbox/.env`

The installer does not overwrite an existing config file.
It replaces the installed skills and prompts with the ones in `aitools/`, so re-run it after editing a skill.

You can override the install locations with:

- `CODE_SANDBOX_BIN_DIR`
- `CODE_SANDBOX_BIN_NAME`
- `CODE_SANDBOX_DATA_DIR`
- `CODE_SANDBOX_CONFIG_DIR`
- `CODE_SANDBOX_CONFIG`

## Usage

Run the sandbox with one or more project directories:

```sh
sandbox <path/to/folder/1> <path/to/folder/2> ...
```

The first time you run an image name, the script opens an interactive prompt where you choose which tools to install.
It then builds the Docker image.
If the image already exists, the script skips the build and starts a container from that image.

Use `-i` or `--image` to select a specific image name.
This is useful if you have multiple sandbox images, such as `my-cpu-sandbox` and `my-gpu-sandbox`.

```sh
sandbox -i <image-name> <path/to/folder/1> <path/to/folder/2> ...
```

Show help:

```sh
sandbox --help
```

## Install Choices

On first run for a new image, you can choose any combination of:

- `cuda`: NVIDIA CUDA support
- `uv`: Python package and virtual environment tooling
- `opencode`: opencode CLI
- `claude-code`: Claude Code CLI
- `codex`: OpenAI Codex CLI
- `pi`: pi.dev coding agent harness
- `neovim`: Neovim plus common plugin/runtime dependencies
- `emacs`: Emacs editor (terminal build, `emacs-nox`)
- `latex`: full LaTeX installation

If you select CUDA, you can specify the release version by setting the env var `CUDA_TAG` in `~/.config/code-sandbox/.env` before building.
The Docker base image is built as `nvidia/cuda:${CUDA_TAG}-devel-ubuntu24.04`.

## Mount Layout

- The container starts in `/workspace`.
- `WORKSPACE` from the config file is mounted at `/workspace`.
- If `WORKSPACE` is empty, the script creates a temporary host directory under `/tmp/code_sandbox_workspace-*` and mounts it at `/workspace`.
- Each project path passed on the command line is mounted at `/home/ubuntu/<folder-name>`.
- Project paths must be directories.
- Two project paths with the same folder name are rejected to avoid mount collisions.

## Persistent Volumes

Persistent paths are mounted only when the matching tool is installed in the image.
The config file controls the host path or Docker volume name used for each mount.
If a value is empty, Docker creates or reuses the default named volume from the script.

### uv

- `~/.config/uv`
- `~/.local/share/uv`
- `~/.cache/uv`

### opencode

- `~/.config/opencode`
- `~/.local/share/opencode`
- `~/.cache/opencode`

### claude-code

- `~/.claude`
- `~/.cache/claude`

### codex

- `~/.codex`

### pi

- `~/.pi/agent`

### neovim

- `~/.config/nvim`
- `~/.local/share/nvim`
- `~/.local/state/nvim`
- `~/.cache/nvim`

### emacs

- `~/.config/emacs`

### latex

- `~/.config/latexmk`
- `~/.local/share/latex`

Set `LATEXMK_CONFIG=./config/latexmk` to mount a host directory containing
`latexmkrc`. Relative host paths are resolved from the directory where
`sandbox` is run.

### fonts

- `~/.local/share/fonts`

Mounted for every image, regardless of the tools installed.
Set `FONTS` to a host directory of `.ttf`/`.otf` files to make them available to LuaLaTeX (`fontspec`) and other fontconfig-aware tools.

### zotero

- `~/zotero` (read-only)

Mounted for every image, regardless of the tools installed.
Set `ZOTERO_HOME` to the host Zotero data directory (the one containing `zotero.sqlite`).
Used by the `zotero` skill.

### chats

- `~/chats`

Mounted for every image, regardless of the tools installed.
Set `CHATS_DIR` to a host directory to keep the transcripts there; otherwise the named volume `chats_dir` is used.
Used by the `chat` skill.

## LLM Skills

Each folder in `aitools/skills/` containing a `SKILL.md` is mounted read-only into the skills directory of every installed harness:

- opencode: `~/.config/opencode/skills/<skill>`
- claude-code: `~/.claude/skills/<skill>`
- codex: `~/.agents/skills/<skill>`
- pi: `~/.pi/agent/skills/<skill>`

Skills are mounted individually, so skills created inside the persistent harness volumes stay visible.
No image rebuild is needed after changing skills.

Available skills:

- `coding-guidelines`: behavioral guidelines for writing, reviewing, and refactoring code
- `uv-environment`: run Python through the agent-only `.venv-code` uv environment
- `jupytext-sync`: keep jupytext-paired `.py` scripts and `.ipynb` notebooks in sync
- `zotero`: find a paper in the Zotero library and read its PDF
- `chat`: on `/chat`, save the session as an Org or Markdown transcript in the chats directory
- `report`: keep `report.tex` in the project root, a LaTeX record of the theory discussed and where it is implemented in the code

## Prompts

`aitools/prompts/` holds prompts to paste into LLM chats outside the sandbox; they are installed with the skills but not mounted.

- `chat-export.md`: export a browser chat (ChatGPT, Claude, Gemini, ...) as an Org or Markdown file with the same structure as the `chat` skill

## Auth Callback Port

When opencode or Codex is installed, the script maps an auth callback port from the host to the container.
It starts at `127.0.0.1:1455` and increments if that port is already used by another sandbox container.

## Sources

- To check available options for the `opencode.json` see [config.json](https://opencode.ai/config.json)
- In case you want to implement something like the `llm-wiki` idea, run `code-sanbox` specifying the path to your wiki folder. copy the generic [guidelines](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) into the llm prompt followed by something like:

  ```
  You are now my LLM WiKi agent. Implement this idea. Create the CLAUDE.md schema file with full rules, set up index.md and log.md, define folder conventions. From now on, every interaction follows the schema.
  ```
