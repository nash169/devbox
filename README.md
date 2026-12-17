# Devbox

Devbox builds and runs a disposable Docker development container with optional tools such as CUDA, uv, opencode, Claude Code, Codex, Pi, Neovim, Emacs, and LaTeX.

## Requirements

- `Docker`
- `whiptail`, used by the first-run installer prompt
- `uuidgen`, used to generate container names
- [NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/), only for the `cuda` choice (the container runs with `--gpus all`)

## Install

Install the launcher as `devbox` and copy its bundled files into XDG paths:

```sh
./install
```

This creates:

- `~/.local/bin/devbox`
- `~/.local/share/devbox/Dockerfile`
- `~/.local/share/devbox/aitools/`
- `~/.config/devbox/.env`

The installer does not overwrite an existing config file.
Settings added to `.env` in later versions are therefore missing from an existing `~/.config/devbox/.env`; copy them over by hand.
It replaces the installed skills and prompts with the ones in `aitools/`, so re-run it after editing a skill.

You can override the install locations with:

- `DEVBOX_BIN_DIR`
- `DEVBOX_BIN_NAME`
- `DEVBOX_DATA_DIR`
- `DEVBOX_CONFIG_DIR`
- `DEVBOX_CONFIG`

### Install Choices

`./install` does not build the Docker image.
The image is built the first time you run `devbox` with a new image name (see [Usage](#usage)), where you can choose any combination of:

- `cuda`: NVIDIA CUDA support
- `uv`: Python package and virtual environment tooling
- `opencode`: opencode CLI
- `claude-code`: Claude Code CLI
- `codex`: OpenAI Codex CLI
- `pi`: pi.dev coding agent harness
- `neovim`: Neovim plus common plugin/runtime dependencies
- `emacs`: Emacs editor (terminal build, `emacs-nox`)
- `latex`: full LaTeX installation

If you select CUDA, the Docker base image is `nvidia/cuda:${CUDA_TAG}`.
To choose the CUDA image, set `CUDA_TAG` to a full tag of [nvidia/cuda](https://hub.docker.com/r/nvidia/cuda/tags) in `~/.config/devbox/.env` before building.
The default is `13.4.3-cudnn-devel-ubuntu26.04`.

> [!WARNING]
> **OpenAI Codex browser login.** When opencode, Codex, or Pi is installed, devbox publishes the callback on `127.0.0.1:1455`, or the next port if another sandbox holds it.
> The browser still redirects to `localhost:1455`, so only the container holding host port `1455` receives the automatic callback. In other containers, use device-code login instead.
>
> **Pi Anthropic browser login.** Pi images also forward `127.0.0.1:53692` for Anthropic’s browser callback. If another devbox already holds that port, the new container skips the mapping; choose **Copy code login (headless)** in Pi instead. Token refresh does not use a callback port.

#### Pi Packages

When pi is installed, the container runs `pi install` on start for each [pi package](https://pi.dev/packages) in `PI_PACKAGES` (space-separated) that `~/.pi/agent/settings.json` does not list yet.
A bare name is an npm package (`pi-subagents` is installed as `npm:pi-subagents`); other pi sources such as `git:github.com/user/repo` are used as written.
The default is `pi-subagents`, which adds subagents to pi.
Set `PI_PACKAGES=` (empty) to install none.

Packages are installed into the persistent `~/.pi/agent` volume, so each is downloaded once, on the first start, and kept across containers and image rebuilds.
Update them inside the container with `pi update --extensions`.
To uninstall one, remove it from `PI_PACKAGES` too; otherwise it is installed again on the next start.

## Usage

Run the sandbox with zero or more project directories, each optionally followed by its container path (see [Mount Layout](#mount-layout)):

```sh
devbox [<path/to/folder>[:<container-path>][:ro] ...]
```

The first time you run an image name, the script opens an interactive prompt where you choose which tools to install.
It then builds the Docker image.
If the image already exists, the script skips the build and starts a container from that image.

Use `-i` or `--image` to select a specific image name.
This is useful if you have multiple sandbox images, such as `my-cpu-sandbox` and `my-gpu-sandbox`.

```sh
devbox -i <image-name> <path/to/folder/1> <path/to/folder/2> ...
```

Show help:

```sh
devbox --help
```

### Mount Layout

- The container starts in `/workspace`.
- `WORKSPACE` from the config file is mounted at `/workspace`.
- If `WORKSPACE` is empty, the script creates a temporary host directory under `/tmp/devbox_workspace-*` and mounts it at `/workspace`.
- Each project path passed on the command line is mounted at `/home/ubuntu/<folder-name>` by default.
- To choose the mount point, write `host-path:container-path`, as with `docker -v`:
  - an absolute container path is used as given;
  - a relative or `~/` container path is placed under `/home/ubuntu`;
  - append `:ro` to mount read-only (also without a container path: `host-path:ro`).
- Project paths must be directories, and host paths cannot contain `:`.
- A project whose container path is already used by another mount (another project, `/workspace`, or one of the [persistent volumes](#persistent-volumes) such as `~/chats` or `~/zotero`) is rejected.

```sh
devbox ~/neuromanifold-prior                   # /home/ubuntu/neuromanifold-prior
devbox ~/neuromanifold-prior:/workspace/nmp    # /workspace/nmp
devbox ~/data/big:data                         # /home/ubuntu/data
devbox ~/data/big:/data:ro                     # /data, read-only
```

## Persistent Volumes

Tool paths are mounted only when the matching tool is installed in the image; `fonts`, `zotero`, and `chats` are mounted for every image.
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
`devbox` is run.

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

## AI Tools

`aitools/` holds the skills mounted into the LLM tools in the container and the prompts for LLM chats outside it.
This section also compares the models available to them.

### Skills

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

### Prompts

`aitools/prompts/` holds prompts to paste into LLM chats outside the sandbox; they are installed with the skills but not mounted.

- `chat-export.md`: export a browser chat (ChatGPT, Claude, Gemini, ...) as an Org or Markdown file with the same structure as the `chat` skill

### Model Comparison

Current OpenAI Codex and Claude models by tier, on 26 November 2026.

| Tier | OpenAI Codex | $ in/out | Context | Claude | $ in/out | Context |
|---|---|---|---|---|---|---|
| Top | `gpt-6.2-astra` | 8 / 40 | 272k | `claude-fable-5-2` | 8 / 40 | 1M |
| Strong | — | | | `claude-opus-5-5` | 4 / 20 | 1M |
| Mid | `gpt-6.2-sol` | 2 / 10 | 500k | `claude-sonnet-5-5` | 2 / 10 | 1M |
| Cheaper | `gpt-6.1-terra` | 1 / 5 | 500k | — | | |
| Cheapest | `gpt-6-luna` | 0.1 / 0.5 | 272k | `claude-haiku-5-5` | 0.1 / 0.5 | 1M |

- **$ in/out**: API list price in US dollars per million input tokens / per million output tokens. Input is everything sent to the model each turn (system prompt, conversation, files, tool results); output is everything it generates, including reasoning, so higher thinking levels cost more output. A token is roughly ¾ of an English word.
- **Context**: the maximum number of input tokens per request.
