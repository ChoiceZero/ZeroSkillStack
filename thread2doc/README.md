<img src="assets/logo.svg" alt="" width="96">

# thread2doc

An agent skill that turns a whole thread into structured Markdown. It asks what you want with selectors, then answers with the `.md` files and nothing else.

Part of the [ZeroSkillStack](https://github.com/ChoiceZero/ZeroSkillStack) gallery.

## What it asks

**1. Which version.** Pick one or several. Each becomes its own file.

| Version | What you get |
|---|---|
| As-is | Every message word for word, under topic headings |
| Restructured | The same information, reworded and grouped by topic |
| Expanded | A deeper version with background and examples. Additions are marked |
| Summary | Outcome, key points, decisions and open questions on about one page |
| Cheatsheet | Commands, values, rules and pitfalls to look up |

**2. Which visuals.** Tables, images from the thread, Mermaid diagrams, callouts and collapsible sections.

**3. What to leave out.** Only if it finds something: sections that look irrelevant, private data, answers that were corrected later, claims without a source.

Links and sources stay next to the text they support. Passwords, tokens and keys are always replaced with `[REDACTED]`, but check a document yourself before you share it.

## Install

From a clone of this repo, copy the folder into a skills directory your agent reads:

```bash
mkdir -p ~/.claude/skills ~/.agents/skills
cp -r thread2doc ~/.claude/skills/            # Claude Code
cp -r thread2doc ~/.agents/skills/            # Codex, Cursor, Gemini CLI, OpenCode, ...
```

Claude Code can also install it as a plugin:

```bash
claude plugin marketplace add ChoiceZero/ZeroSkillStack
claude plugin install thread2doc@choicezero-skills
```

## Use

Run `/thread2doc` in the thread, or ask: "turn this thread into a doc", "make a cheatsheet of this chat", "save this conversation as markdown".

It also takes a thread that you paste or that is in a file: `/thread2doc support-chat.txt`.

Files are saved in the working directory as `<topic>-<version>.md`, for example `postgres-backup-cheatsheet.md`. Local images go in a folder beside the document.

## Developer

[Unax Martinez Llorente (ChoiceZero)](https://github.com/ChoiceZero)

## Support

[![GitHub Sponsors](https://img.shields.io/badge/GitHub_Sponsors-bf3989?logo=githubsponsors&logoColor=white)](https://github.com/sponsors/ChoiceZero)
[![Buy Me a Coffee](https://img.shields.io/badge/Buy_Me_a_Coffee-ffdd00?logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/ChoiceZero)

## License

[MIT](https://github.com/ChoiceZero/ZeroSkillStack/blob/main/LICENSE)

---

Developed in the Basque Country, Spain
