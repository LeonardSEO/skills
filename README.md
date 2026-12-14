![LeonardSEO / Agent Skills](.github/banner.svg)

<p align="center">
  <strong>My personal collection of skills for the tasks I repeat across projects.</strong><br>
  <a href="#install">Install</a> &nbsp; · &nbsp;
  <a href="#choose-what-to-install">Choose what to install</a> &nbsp; · &nbsp;
  <a href="#add-a-skill">Add a skill</a> &nbsp; · &nbsp;
  <a href="https://github.com/vercel-labs/skills/blob/main/docs/commands.md">CLI reference ↗</a>
</p>

## Install

With [Node.js](https://nodejs.org/) 22.20 or later, run this from your project directory.

```sh
npx skills add LeonardSEO/skills --all
```

This installs every skill for **all supported agents** in the current project. The skills CLI skips its selection and confirmation prompts. To choose the agents yourself, omit `--all`.

## Choose what to install

Preview the collection without installing anything.

```sh
npx skills add LeonardSEO/skills --list
```

| Goal | Command |
| :--- | :--- |
| Pick skills and agents interactively | `npx skills add LeonardSEO/skills` |
| Install everything for Codex in this project | `npx skills add LeonardSEO/skills --skill '*' -a codex -y` |
| Install everything for Codex across projects | `npx skills add LeonardSEO/skills --skill '*' -a codex -g -y` |
| Install one skill by name | `npx skills add LeonardSEO/skills --skill <name>` |

Replace `<name>` with a name from the preview. Run `npx skills list` to check your project installation, or `npx skills list -g` for global skills.

## Add a skill

Each top-level folder holds one skill. Open its `SKILL.md` to see when it applies and what it does.

For example, to add a skill that turns commits into release notes, create `release-notes/SKILL.md` with the following content.

```markdown
---
name: release-notes
description: Draft user-facing release notes from a Git commit range.
---

Group changes by what users can now do. Put breaking changes first,
include migration steps when available, and omit internal refactors.
```

Run `npx skills add . --list` from the repository root to check discovery. Once the folder is published, the next full install includes it automatically.

---

Maintained by [LeonardSEO](https://github.com/LeonardSEO) · [Agent Skills specification](https://agentskills.io/specification) · [Repository guidelines](AGENTS.md)
