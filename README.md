![LeonardSEO / Agent Skills](.github/banner.svg)

<p align="center">
  <strong>My personal collection of skills for the tasks I repeat across projects.</strong><br>
  <a href="#install">Install</a> &nbsp; · &nbsp;
  <a href="#skills">Skills A–Z</a> &nbsp; · &nbsp;
  <a href="#codex-plugins">Codex plugins</a> &nbsp; · &nbsp;
  <a href="#add-a-skill">Add a skill</a> &nbsp; · &nbsp;
  <a href="https://github.com/vercel-labs/skills/blob/main/docs/commands.md">CLI reference ↗</a>
</p>

## Install

Run from your project directory with [Node.js](https://nodejs.org/) 22.20 or later. Pick **one** of the following options.

**Full collection · 22 skills**

```sh
npx github:LeonardSEO/skills skills --all
```

The [installer](install.mjs) runs the skills CLI twice. It installs the 20 skills in this repository, then fetches just `evidence-driven-testing` and `new-feature` directly from [rstack](https://github.com/michaelshimeles/rstack#sources-and-licenses). Both steps target all supported agents in the current project. Existing skills with matching names may be replaced.

**This repository only · 20 skills**

```sh
npx skills add LeonardSEO/skills --all
```

Both options skip the skills CLI's selection prompts. [Codex plugins](#codex-plugins) have a separate installer.

## Choose what to install

Preview the 20 bundled skills without installing anything.

```sh
npx skills add LeonardSEO/skills --list
```

| Goal | Command |
| :--- | :--- |
| Pick skills and agents interactively | `npx skills add LeonardSEO/skills` |
| Install bundled skills for Codex in this project | `npx skills add LeonardSEO/skills --skill '*' -a codex -y` |
| Install bundled skills for Codex across projects | `npx skills add LeonardSEO/skills --skill '*' -a codex -g -y` |
| Install one skill by name | `npx skills add LeonardSEO/skills --skill <name>` |

Replace `<name>` with a name from the preview. Run `npx skills list` to check your project installation, or `npx skills list -g` for global skills.

## Skills

| Skill | What it helps with | Source |
| :--- | :--- | :--- |
| [agent-browser](agent-browser/SKILL.md) | Drive a browser through the agent-browser CLI. | [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser/tree/d0f06133e8e30f699c6ac7d435e4dd04c899beea/skills/agent-browser) |
| [apple-design](apple-design/SKILL.md) | Review Apple interfaces for layout, typography and accessibility. | [dickwu/apple-design-skill](https://github.com/dickwu/apple-design-skill/tree/244c4464ceac61de5aedbf5e406fe4734bade999/plugin/skills/apple-design) |
| [brainstorming](brainstorming/SKILL.md) | Turn a rough idea into an agreed design. | [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming) |
| [create-verification-skill](create-verification-skill/SKILL.md) | Generate a project-specific verification workflow for Cursor. | [cursor/plugins](https://github.com/cursor/plugins/tree/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/create-verification-skill) |
| [design-taste-frontend](design-taste-frontend/SKILL.md) | Build company sites with a consistent visual direction. | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill/tree/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill) |
| [evidence-driven-testing](https://github.com/michaelshimeles/rstack/tree/main/evidence-driven-testing) ¹ | Record test evidence and summarize observed behavior. | [michaelshimeles/rstack](https://github.com/michaelshimeles/rstack/tree/main/evidence-driven-testing) |
| [find-skills](find-skills/SKILL.md) | Find skills for a task and learn how to install them. | [vercel-labs/skills](https://github.com/vercel-labs/skills/tree/5a6667828c196eb777dd1dc55189464b6f08a333/skills/find-skills) |
| [frontend-design](frontend-design/SKILL.md) | Create distinctive web interfaces and components. | [anthropics/skills](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design) |
| [grill-with-docs](grill-with-docs/SKILL.md) | Challenge a plan and capture decisions in a glossary and ADRs. | [mattpocock/skills](https://github.com/mattpocock/skills/tree/dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf/skills/engineering/grill-with-docs) |
| [humanize-writing](humanize-writing/SKILL.md) | Edit formulaic prose while preserving facts and voice. | [Local adaptation](humanize-writing/references/sources.md) |
| [improve-codebase-architecture](improve-codebase-architecture/SKILL.md) | Identify opportunities to simplify module interfaces. | [mattpocock/skills](https://github.com/mattpocock/skills/tree/dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf/skills/engineering/improve-codebase-architecture) |
| [new-feature](https://github.com/michaelshimeles/rstack/tree/main/new-feature) ¹ | Isolate a change in its own Git worktree. | [michaelshimeles/rstack](https://github.com/michaelshimeles/rstack/tree/main/new-feature) |
| [systematic-debugging](systematic-debugging/SKILL.md) | Trace a failure to its cause before choosing a fix. | [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills/systematic-debugging) |
| [test-driven-development](test-driven-development/SKILL.md) | Write a failing test, implement the behavior, then refactor. | [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills/test-driven-development) |
| [thermo-nuclear-code-quality-review](thermo-nuclear-code-quality-review/SKILL.md) | Review abstractions, branching and maintainability in depth. | [cursor/plugins](https://github.com/cursor/plugins/tree/0a7e681e52d45436846fd182ca728e7d5b5f7435/thermos/skills/thermo-nuclear-code-quality-review) |
| [unslop](unslop/SKILL.md) | Give a generic interface a visual identity. | [heydamir/unslop](https://github.com/heydamir/unslop/tree/896748a3220f50b16070b065941d9abba9e9b4f3/skills/unslop) |
| [unslop-ui](unslop-ui/SKILL.md) | Remove redundant copy, decoration and chart clutter. | [felipebasurto/unslop-ui](https://github.com/felipebasurto/unslop-ui/tree/78cf65d311da128c7f0a9ea25f62731056834251/skills/unslop-ui) |
| [untangle-codebase](untangle-codebase/SKILL.md) | Simplify tangled code and make changes easier to verify. | [caldoai/skills](https://github.com/caldoai/skills/tree/d5b68dace378219890d821adb3685538e2c69b04/skills/untangle-codebase) |
| [ux-clarity](ux-clarity/SKILL.md) | Improve navigation, information hierarchy and task flows. | [LeonardSEO/ux-clarity](https://github.com/LeonardSEO/ux-clarity/tree/723a579ff71ca7bcca74adbdf422e722f07e3377) |
| [vercel-react-best-practices](vercel-react-best-practices/SKILL.md) | Improve React and Next.js rendering, data fetching and bundles. | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills/tree/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/react-best-practices) |
| [verification-before-completion](verification-before-completion/SKILL.md) | Check claims of completion against fresh evidence. | [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills/verification-before-completion) |
| [writing-plans](writing-plans/SKILL.md) | Break a specification into implementable steps. | [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-plans) |

¹ Fetched directly by the full installer. The upstream project provides no redistribution license for these two skills. To add just those two to an existing installation, run:

```sh
npx skills add michaelshimeles/rstack --skill evidence-driven-testing new-feature --agent '*' -y
```

<details>
<summary>Dependencies, adaptations and licenses</summary>

- `agent-browser` needs the [agent-browser CLI and browser](https://github.com/vercel-labs/agent-browser#installation). The skill provides instructions only.
- `apple-design` uses the author's plugin edition, which omits Apple's guideline text. See the [notice](apple-design/NOTICE.md).
- `grill-with-docs` and `improve-codebase-architecture` include Matt Pocock's supporting instructions as local references so each works independently.
- The Superpowers entries are individual skills. Some handoffs in `writing-plans` assume the [full Superpowers plugin](https://github.com/obra/superpowers) is installed.
- Each bundled skill carries its own license. Source links point to the revisions used. [Unslop](unslop/ATTRIBUTION.md) by Damir Sokolovsky is shared under CC BY 4.0. Bundled assets may have separate credits and terms.

</details>

## Codex plugins

Install all three for the current **Codex profile**. This changes your configured marketplaces and enables plugins across projects. You need Git and a [Codex CLI](https://developers.openai.com/codex/cli/) with `codex plugin add` support.

```sh
npx github:LeonardSEO/skills plugins --all
```

| Plugin | Purpose |
| :--- | :--- |
| [Performance Engineering](https://github.com/LeonardSEO/performance-engineering) | Benchmark a workflow, compare designs and verify speedups. |
| [Ponytail](https://github.com/DietrichGebert/ponytail) | Keep implementations small and verification focused. |
| [Pstack for Codex](https://github.com/LeonardSEO/pstack-for-codex) | Add planning, code review and verification workflows. |

Pstack also provides Codex versions of `create-verification-skill` and `thermo-nuclear-code-quality-review`. The standalone versions in this collection come from Cursor.

<details>
<summary>Install just one plugin with the Codex CLI</summary>

Run the pair of commands for the plugin you want.

```sh
# Performance Engineering
codex plugin marketplace add LeonardSEO/performance-engineering
codex plugin add performance-engineering@performance-engineering

# Ponytail
codex plugin marketplace add DietrichGebert/ponytail
codex plugin add ponytail@ponytail

# Pstack for Codex
codex plugin marketplace add LeonardSEO/pstack-for-codex
codex plugin add pstack-for-codex@leonardseo-pstack
```

</details>

## Weekly updates

Every Monday at 06:17 UTC, [Update skills](https://github.com/LeonardSEO/skills/actions/workflows/update-skills.yml) compares the pinned skills above with their upstream default branches. You can also select **Run workflow** on `main`.

When files change, the workflow tests a fresh installation, opens one pull request and squash-merges it into `main`. A renamed skill, conflicting local edit or changed license file stops the update for review. The installation check does not evaluate the behavior of new instructions or scripts.

`humanize-writing` is maintained locally. The two rstack skills and the Codex plugins come directly from their sources at install time. Existing installations are unchanged.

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
