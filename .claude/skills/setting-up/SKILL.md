---
name: setting-up
description: First-time setup and repair of this repo for making trip reports - check and install Python 3.11+, Ghostscript and the tripreport tool, then prove it works with a sample build. Use it when the user says "set this up", "paruošk saugyklą darbui", "install", or when `.venv/bin/tripreport` is missing, a build fails on an import, or no web copy is written.
---

# Setting up the repository

Most people using this repo are climbers, not programmers. Do the work yourself, explain each step in one
plain sentence (in the user's language: Lithuanian if they write Lithuanian), and never leave them with a
bare error message.

## 1. Check what is there

```bash
make check          # python for setup, tripreport, ghostscript
```

If `make` itself is missing (Windows), check by hand: `python --version` (or `py -3 --version`),
`gs --version` (Windows: `gswin64c --version`).

## 2. Install what is missing

Installing system software needs the user's password or an installer they click through, so you usually
cannot do it yourself. Give them the exact step and wait.

| Missing | macOS | Windows | Linux (Debian/Ubuntu) |
|---|---|---|---|
| Python 3.11+ (macOS ships 3.9, which is too old) | `brew install python@3.13`; without Homebrew, the installer from python.org | python.org installer (tick "Add python.exe to PATH") or `winget install Python.Python.3.13` | `sudo apt install python3 python3-venv` (check the version) |
| Ghostscript (the light web copy of the PDF) | `brew install ghostscript` | `winget install ArtifexSoftware.GhostScript`, then make sure `gswin64c` is on PATH | `sudo apt install ghostscript` |
| Homebrew (macOS, only if they have none) | the one-line installer on brew.sh | – | – |

Ghostscript is optional: without it the full PDF is still built, only the web copy is missing. Say so
instead of stopping.

## 3. Install the tool

```bash
make setup          # picks the newest Python >= 3.11, makes .venv, installs ".[dev,tiles]"
```

Without `make` (Windows):

```bash
py -3.13 -m venv .venv
.venv\Scripts\python -m pip install -e ".[dev,tiles]"
```

On Windows the tool is then `.venv\Scripts\tripreport`; everywhere else `.venv/bin/tripreport`. The
`tiles` extra is needed for the real map under the route (`map.basemap: tiles`).

## 4. Prove it works

```bash
.venv/bin/tripreport sample reports/sample
.venv/bin/tripreport build reports/sample --lang lt --png reports/sample/out/preview --ppi 60
```

Look at one or two of the page images, then tell the user where the PDF is
(`reports/sample/out/report-lt.pdf`) and that the examples in `examples/` show what finished reports
look like. Offer to start their first report (the `making-a-report` skill).

## Troubleshooting

- `make setup` says Python 3.11 or newer is needed: install it (step 2), open a new terminal session, retry.
- A build fails with `ModuleNotFoundError`: the venv is incomplete; run `make setup` again.
- "tiles unavailable" warning: no network on the first build of a trip with `map.basemap: tiles`, or the
  `tiles` extra is missing. Later builds use the cached `basemap.jpg`.
- "no web copy written": Ghostscript is missing (step 2).
- Never install packages globally with `sudo pip`; everything goes in `.venv`.
