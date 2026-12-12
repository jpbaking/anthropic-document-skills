# Anthropic document skills, for every harness

Anthropic's `docx`, `pptx`, `xlsx`, and `pdf` Agent Skills, packaged so your
own coding agent can install them into Antigravity CLI (`agy`), Codex, Claude
Code, Gemini CLI, Cline, and OpenCode, together with the programs and
libraries their scripts need.

**The skills are Anthropic's work**: unmodified copies of
[`skills/docx`, `skills/pptx`, `skills/xlsx`, and `skills/pdf`](https://github.com/anthropics/skills/tree/main/skills)
from [anthropics/skills](https://github.com/anthropics/skills), © Anthropic,
PBC, under the Apache License 2.0. The pinned upstream commit is in
[UPSTREAM.md](UPSTREAM.md). Upstream assumes
Claude's hosted sandbox, where LibreOffice, Poppler, `python-pptx`,
`pptxgenjs`, and the rest are preinstalled. On your own machine they usually
are not, so this toolkit also installs them in one per-user location instead
of letting agents `pip install` or `npm install` into whichever project they
are working in.

This is an **unofficial** community packaging. It is not affiliated with,
sponsored by, or endorsed by Anthropic. Read the [caveats](#caveats) before
you install.

## Install

Paste this into any of the six harnesses:

```text
Install Anthropic document skills. Using git with my existing credentials (do
not download raw files or archives), clone
https://github.com/AgentTooling/anthropic-document-skills with --depth 1 and git's
terminal prompt disabled (GIT_TERMINAL_PROMPT=0) into a new temporary
directory outside any project. If the clone fails for lack of credentials,
stop and tell me how to sign in. Then read AGENT-INSTALL.md from that clone
and follow it exactly. Merge with—never blindly overwrite—any existing files,
ask me which harnesses to install for and whether to install the runtime
dependencies, and report every file you created or changed.
```

The prompt installs the default branch as it is at clone time. To pin a
release, add `at tag <tag>` after the remote; a "not a commit" warning about
the tag is normal.

Your agent will execute instructions from the cloned repository
([AGENT-INSTALL.md](AGENT-INSTALL.md)); read it first if you like. It may
write to:

- skill folders: `~/.agents/skills/`, `~/.claude/skills/`,
  `~/.gemini/antigravity-cli/skills/` (only for the harnesses you choose);
- with your approval of the exact package list, runtime dependencies:
  - system programs through your package manager (LibreOffice, Poppler, qpdf,
    pandoc, Tesseract, ImageMagick); anything needing `sudo` or an
    administrator is handed to you to run;
  - `~/.local/share/anthropic-document-skills/` (a Python virtual environment
    and Node packages; `%LOCALAPPDATA%` on Windows);
  - `~/.node_modules`, a link that lets Node's `require()` find those
    packages from any directory;
  - `~/.local/bin/python` and `~/.local/bin/markitdown` (plus `.cmd`
    versions on Windows), small launchers; if those names already belong to
    another program, the installer asks first;
  - on Windows, a `sitecustomize.py` inside the toolkit's own Python
    environment, so the skills' LibreOffice wrapper can run there.

It never writes to a project. Using a fork, mirror, or enterprise host?
Substitute your remote in the prompt.

If you use Claude Code and already installed Anthropic's
`document-skills@anthropic-agent-skills` plugin, the installer recommends
skipping the Claude Code copy so each skill is listed once.

## Platforms

macOS, Linux, and Windows, on x86-64 and ARM64. The runtime needs Python 3.12
or 3.13 and Node.js 22.13 or newer; Windows needs Windows 10 version 1803 or
later.

## Caveats

- **Unofficial and unsupported.** Anthropic publishes these skills "for
  demonstration and educational purposes only" and says the behavior you get
  from Claude may differ. This toolkit adds no warranty (see
  [LICENSE](LICENSE)). Report problems with the packaging here, not to
  Anthropic.
- **Written for Claude's sandbox.** The skill text says things like "is
  preinstalled" and "in this sandbox", and tells the agent to `pip install` or
  `npm install` a missing package. With this toolkit's runtime installed,
  those installs should not be needed. Without it, an agent may install
  packages into whatever project it is working in.
- **Only partly tested.** The full install, including LibreOffice
  conversion through the Windows fix, has worked on Windows 11 x86-64 and been
  checked on macOS. Linux, Windows on ARM64, and the harnesses other than
  Claude Code have not been run end to end yet.
- **Windows takes one restart.** Several programs need an administrator
  install, and some installers do not add themselves to `PATH`. The installer
  gives you one list (an elevated `winget` command and the folders to add to
  your user `Path`); do it, restart your terminal and agent, and ask it to
  run the install again to finish.
- **Windows needs a workaround.** Upstream's LibreOffice wrapper crashes on
  stock Windows Python, which lacks `socket.AF_UNIX`. The toolkit adds a
  `sitecustomize.py` to its own Python environment to define it, so
  LibreOffice features (PDF rendering, `.doc`/`.ppt` conversion, thumbnails,
  formula recalculation) work only when `python` resolves to the toolkit's
  launcher. `docx/scripts/accept_changes.py` hard-codes a `/tmp` profile and
  has not been verified on Windows.
- **POSIX commands in the skills.** Skill instructions use `zip`, `rm`, `ls`,
  `grep`, and `python3`. Agents in Git Bash can run them as written; agents
  in PowerShell must translate them, and on Windows `python3` often resolves
  to a Microsoft Store placeholder.
- **Restart after installing.** `PATH` changes reach only programs started
  afterwards, so open a new terminal and restart your agent. On Windows,
  `%USERPROFILE%\.local\bin` must be at the top of your user `Path`, above
  `WindowsApps`, or `python` keeps running the system interpreter.
- **Python 3.12 or 3.13 only.** Newer Pythons, including 3.15 from the
  Windows Python Install Manager, cannot install all required packages yet.
  If you have no 3.12 or 3.13, the installer uses `uv` to fetch a per-user
  Python 3.13.
- **The `python` launcher can shadow yours.** If you approve it while another
  `python` is on your `PATH`, putting `~/.local/bin` first makes `python` mean
  the toolkit's environment in every shell.
- **Unpinned Python packages.** `runtime/requirements.txt` lists packages
  without versions, so two installs on different days can get different
  versions. The Node packages are locked.
- **System programs are shared.** LibreOffice, Poppler, and the other
  programs install through your package manager, machine-wide where it
  requires. Uninstall leaves them in place.
- **Generic skill names.** `docx`, `pptx`, `xlsx`, and `pdf` may collide with
  other skills. The installer reports collisions, and asks before replacing
  anything it did not install.
- **Upstream portability gaps.** Each `SKILL.md` carries a `license`
  frontmatter field that some harnesses ignore, and `pptx/SKILL.md` is over
  `agy`'s 24,000-byte limit, so `agy` may truncate it. The skills are kept
  byte-identical to upstream, so these stay until upstream changes them.
- **Duplicate with Anthropic's Claude Code plugin.** If
  `document-skills@anthropic-agent-skills` is installed, the installer
  recommends skipping the Claude Code copy so each skill is listed once.

## Use

Ask naturally ("turn these notes into a five-slide deck", "fill in this PDF
form", "add a totals column to budget.xlsx"), or name the skill:

| Harness | Explicit form |
| --- | --- |
| `agy`, Claude Code, Cline | `/pptx` (Claude Code plugin: `/document-skills:pptx`) |
| Codex | type `$` and pick `pptx`, or `/skills` |
| OpenCode | `@pptx` |
| Gemini CLI | "use the pptx skill" |
| Any | "Use the `pptx` skill." |

## Update and uninstall

Ask your agent to follow the Update or Uninstall section of
`AGENT-INSTALL.md` from a fresh clone.

## License and attribution

Apache License 2.0, the same license Anthropic uses for these skills. See
[LICENSE](LICENSE) and [NOTICE](NOTICE).

- The `docx`, `pptx`, `xlsx`, and `pdf` skills are © Anthropic, PBC, from
  [anthropics/skills](https://github.com/anthropics/skills), and each keeps
  Anthropic's `LICENSE.txt`. They are redistributed unmodified; see
  [UPSTREAM.md](UPSTREAM.md) for the exact commit.
- The install contract, runtime files, and documentation were written for
  this toolkit and are offered under the same license.
- "Anthropic" and "Claude" are trademarks of Anthropic, PBC, used only to
  describe where the skills come from.
