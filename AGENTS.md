# LeonardSEO/skills

This repository holds Leonard's personal collection of reusable agent skills. Leonard chooses which skills belong here. People can install the whole collection with `npx github:LeonardSEO/skills skills --all`.

## Maintain the collection

- Keep one skill per top-level directory, with a case-sensitive `SKILL.md` entry point. Keep the repository root free of a standalone `SKILL.md`.
- Use a unique lowercase, hyphen-separated folder name. Match it exactly in the YAML `name` field. Write a `description` that explains what the skill does and when to use it.
- Keep instructions and resources portable. Put any scripts, references or assets inside the skill folder and link to them with relative paths. Each skill must work when installed on its own.
- Preserve published names because people use them with `--skill`. Discuss renames or removals with Leonard first.
- Only include material intended for redistribution. Leave out credentials, customer data, machine-specific paths and local agent settings.

## Check a change

Run `npx skills add . --list` at the repository root after adding or renaming a skill. Confirm that the expected names appear exactly once. For changes to installation behavior, test from a disposable project using the absolute repository path as the source. Keep generated installation files out of this repository.

Keep the README catalog sorted by skill name and link to each imported revision. Preserve licenses, supporting files and local adaptations. Update the counts when the collection changes.

The full installer fetches two rstack skills directly from their author. Keep the explicit selection to avoid replacing `unslop`. Keep plugin installation separate and test each supported CLI in an isolated home and profile. Keep the README agent-neutral, including examples and links.

The weekly updater reads commit-pinned GitHub URLs from the README table. When adding an upstream skill, keep the same link format and reproduce any local adaptations in `.github/update_skills.py`. Register locally maintained skills alongside `humanize-writing` in the exclusion set. Run `python3 -B -m unittest discover -s .github` after changing the updater.
