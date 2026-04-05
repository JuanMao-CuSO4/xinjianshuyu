# xinjian-shuyu-column

Reusable skill for generating or refining a complete `心笺书语` university psychology column issue.

This package is structured so it can be dropped into a skills directory and used by tools that support `SKILL.md`-style agent skills, including Codex and OpenCode.

## What is included

- `SKILL.md`: the skill entry point
- `references/`: supporting guidance, templates, and output structure
- `templates/xinjian-shuyu-template.docx`: default DOCX layout template
- `scripts/generate_template.py`: rebuilds the default DOCX template
- `agents/openai.yaml`: optional Codex-facing UI metadata

## Compatibility

- Codex: supported
- OpenCode: supported

The skill itself does not depend on absolute local paths. All internal references are repository-relative.

## Dependency

For Markdown-only use, this skill works by itself.

For Word/DOCX workflows, install a host-side `doc` skill or equivalent DOCX-capable workflow in your agent environment. This skill expects that capability to exist when the user asks for DOCX output or provides a Word template.

## Quick install

### Option 1: install with the bundled script

Global install for Codex:

```bash
python scripts/install_skill.py --tool codex
```

Global install for OpenCode:

```bash
python scripts/install_skill.py --tool opencode
```

Project-local install for OpenCode:

```bash
python scripts/install_skill.py --tool opencode --scope project --project-root /path/to/your/project
```

Use `--force` to replace an existing installed copy.

The installer honors:

- `CODEX_HOME` for Codex
- `OPENCODE_CONFIG_DIR` for OpenCode

### Option 2: copy the folder manually

Install this folder as `xinjian-shuyu-column/` under one of these locations:

- Codex global: `~/.codex/skills/xinjian-shuyu-column/`
- Codex global with custom home: `$CODEX_HOME/skills/xinjian-shuyu-column/`
- OpenCode global: `~/.config/opencode/skills/xinjian-shuyu-column/`
- OpenCode project-local: `.opencode/skills/xinjian-shuyu-column/`
- OpenCode compatible fallback: `.agents/skills/xinjian-shuyu-column/`

For OpenCode, the documented skill discovery paths include `.opencode/skills/<name>/SKILL.md`, `~/.config/opencode/skills/<name>/SKILL.md`, and compatible `.agents/skills` or `.claude/skills` locations.

## Usage

Ask the agent to use the skill explicitly, for example:

```text
Use xinjian-shuyu-column to write a 心笺书语 draft about procrastination for university students.
```

Or provide the skill name in the prompt when your host tool supports automatic skill routing.

Recommended user inputs:

- `core_theory_or_pain_point`
- `credited_name`
- optional `book_title`
- optional `word_template`

## Optional Python dependency

You only need Python dependencies if you want to regenerate the bundled DOCX template locally.

Install:

```bash
python -m pip install -r requirements.txt
```

Then run:

```bash
python scripts/generate_template.py
```

## Notes for sharing

- Keep the folder name as `xinjian-shuyu-column`.
- Preserve the internal directory layout.
- Read and save all Chinese Markdown and text files as UTF-8.
- If your host tool supports explicit file encoding control, force UTF-8 when loading `SKILL.md`, `references/*.md`, and generated Markdown output.
- `agents/openai.yaml` is optional metadata; hosts that do not use it can safely ignore it.

## Sources

- [OpenCode skills docs](https://opencode.ai/docs/skills)
- [OpenCode config docs](https://opencode.ai/docs/config/)
