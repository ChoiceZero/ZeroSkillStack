# ZeroSkillStack

A gallery of agent skills. Each skill lives in its own folder with its README, `SKILL.md` and bundled files, ready to copy into any harness that reads `SKILL.md` skills or install as a plugin in Claude Code.

## Skills

| Skill | What it does |
|---|---|
| [finish-app](finish-app/README.md) | Pick the missing pieces of a finished app from a checklist and have them built: pages, licenses, docs, sponsor links, CI and releases. |

## Install

Copy a skill folder into a skills directory your agent reads. For example, with `finish-app`:

```bash
mkdir -p ~/.claude/skills ~/.agents/skills
cp -r finish-app ~/.claude/skills/            # Claude Code
cp -r finish-app ~/.agents/skills/            # Codex, Cursor, Gemini CLI, OpenCode, ...
```

Or copy it into `.agents/skills/` or `.claude/skills/` inside a project. Claude Code also installs it as a plugin:

```bash
claude plugin marketplace add ChoiceZero/ZeroSkillStack
claude plugin install finish-app@choicezero-skills
```

## Layout

```
finish-app/    the skill, its README and its bundled files
.claude-plugin/marketplace.json    the Claude Code plugin marketplace
CHANGELOG.md   release notes for the stack
tests/         tests for the repository scripts
```

## Developer

[Unax Martinez Llorente (ChoiceZero)](https://github.com/ChoiceZero)

## Support

[![GitHub Sponsors](https://img.shields.io/badge/GitHub_Sponsors-bf3989?logo=githubsponsors&logoColor=white)](https://github.com/sponsors/ChoiceZero)
[![Buy Me a Coffee](https://img.shields.io/badge/Buy_Me_a_Coffee-ffdd00?logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/ChoiceZero)

## License

[MIT](LICENSE)
