# Claude Code quickstart

Open a terminal in a project you control. You need Python 3.9+, a working Claude Code sign-in and the Prompt Forge repository downloaded. From its clone, run the safe installer with your project’s full path in place of `/path/to/project`:

```sh
python3 scripts/install.py --root /path/to/project/.claude/skills
```

From your project directory, run `claude`. In the new session type this as a single turn:

> /prompt-forge I want to make volunteer handovers easier.

Claude Code reads the skill and its supporting files from `.claude/skills/prompt-forge/`. If you prefer one-chat use, paste the [first-message text](../../portable/start.txt) in an authenticated session. An account with browser-only access can use the [Claude chat guide](claude.md). [Claude Code skills](https://code.claude.com/docs/en/skills)

## Refine and finish

For the sample idea, expect one focused question about the handover and a **Draft now** shortcut. Answer in your own words. To test a correction and get a draft immediately, send:

> Actually, make it an Excel workbook for the incoming shift lead. Save as Shift.xlsx. Draft now.

Check the copyable prompt for the workbook format, `Shift.xlsx`, and the incoming shift lead. Use `Finalize. Prompt only.` when the prompt is ready. To make the workbook later, paste the finished prompt into an assistant with file tools and ask it to carry it out.

**Resume elsewhere.** Before leaving an unfinished interview, say `Save a brief` and copy the reply. In a fresh session, invoke the skill and paste the entire saved brief in that message. The next question should address the remaining decision. For a longer interview with the complete reference material, paste the [extended instructions](../../portable/prompt-forge.md) and your idea or brief together.

[Product test results and remaining smoke checks](../VALIDATION-v0.5.0.md)
