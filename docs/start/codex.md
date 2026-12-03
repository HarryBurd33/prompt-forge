# Codex quickstart

Open Codex desktop or the Codex CLI with an authorized account. For a fresh native install, run these commands in a terminal with Git and Python 3.9+:

```sh
git clone https://github.com/HarryBurd33/prompt-forge.git
cd prompt-forge
python3 scripts/install.py --root ~/.agents/skills
```

Already installed? From an updated clone, run `python3 scripts/install.py --root ~/.codex/skills --upgrade` if that is where your existing skill lives. Substitute its actual root. The helper backs up a recognized version and refuses an edited copy. Open a new Codex chat. If the picker still lists the old version, restart Codex. [Native skill discovery](https://learn.chatgpt.com/docs/build-skills) · [Migration and rollback](../MIGRATION.md)

Send this as your first message:

> Use $prompt-forge. I’ve got a rough idea about making volunteer handovers easier. Help me turn it into a standalone prompt.

## Refine and finish

For the sample idea, expect one focused question about the handover and a **Draft now** shortcut. Answer in your own words. To test a correction and get a draft immediately, send:

> Actually, make it an Excel workbook for the incoming shift lead. Save as Shift.xlsx. Draft now.

Check the copyable prompt for the workbook format, `Shift.xlsx`, and the incoming shift lead. Use `Finalize. Prompt only.` when the prompt is ready. To make the workbook later, paste the finished prompt into an assistant with file tools and ask it to carry it out.

**Resume elsewhere.** Before leaving an unfinished interview, say `Save a brief` and copy the reply. In a fresh session, invoke the skill and paste the entire saved brief in that message. The next question should address the remaining decision. For a longer interview with the complete reference material, paste the [extended instructions](../../portable/prompt-forge.md) and your idea or brief together.

[Product test results and remaining smoke checks](../VALIDATION-v0.5.0.md)
