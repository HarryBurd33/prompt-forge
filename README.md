# Prompt Forge

Prompt Forge helps you turn a rough idea into one prompt you can copy into a fresh chat. When you propose a solution, it weighs the strongest credible objection, compares a simpler option, and tells you what evidence would change its recommendation. It asks one consequential question at a time and carries your decision into the finished prompt. Say **Draft now** whenever you have enough to try it. The downstream task begins when you request execution.

## Start here

Pick the **product you open**. A model name identifies what answers inside that product. Each guide walks through the same volunteer-handover example so you can substitute your own idea on the first turn.

| I use… | How to start | Quickstart |
| --- | --- | --- |
| Codex desktop or CLI | Install the skill and mention `$prompt-forge` | [Codex](docs/start/codex.md) |
| ChatGPT **Work** | Select **Work** and paste one message | [ChatGPT Work mode](docs/start/chatgpt-work.md) |
| Ordinary ChatGPT | Select **Chat** and paste one message | [ChatGPT chat](docs/start/chatgpt.md) |
| Claude in a browser | Open a new chat and paste one message | [Claude chat](docs/start/claude.md) |
| Claude Code | Install the project skill and invoke `/prompt-forge` | [Claude Code](docs/start/claude-code.md) |
| Gemini in a browser | Open a new Gemini chat and paste one message | [Gemini chat](docs/start/gemini.md) |
| Google AI Studio | Start a playground chat on your authorized tier | [AI Studio](docs/start/ai-studio.md) |
| Qwen Chat or a local Qwen model | Open Qwen Chat, or use the tested short exchange in llama.cpp | [Qwen](docs/start/qwen.md) |
| Kimi | Open a Kimi chat and select a chat model | [Kimi](docs/start/kimi.md) |
| Amazon Ergo | Select Ergo-1.0 in the Amazon Bedrock playground | [Ergo on Bedrock](docs/start/ergo.md) |
| Another instruction-following model | Run an instruction-tuned GGUF with llama.cpp | [Local runner and adaptation recipe](docs/start/other-models.md) |

**Try it without installing anything.** Open the [first-message text](portable/start.txt), choose **Raw** or **Copy raw file** on GitHub, and paste the entire text into a new chat. Keep the last line to try the sample, or replace it with your idea before pressing Send. Answer the opening question, or reply `Actually, make it an Excel workbook for the incoming shift lead. Save as Shift.xlsx. Draft now.` You should receive one standalone prompt you can use elsewhere. To move an unfinished interview to another chat, say `Save a brief` and copy its reply. Use the same quickstart in the new chat with that brief in place of the example idea.

The [v0.5.0 validation report](docs/VALIDATION-v0.5.0.md) records which products returned live replies in that release. The [complete portable instructions](portable/prompt-forge.md) include the artifact, companion and routing references for longer sessions.

## Find out whether an idea is worth pursuing

> Use $prompt-forge. I want to build a neighborhood tool-sharing app because people keep buying tools they only need once.

During ordinary refinement, Prompt Forge should take the idea seriously enough to disagree. A directory could help neighbors find a drill. But if neighbors already know who owns one and hesitate because they worry about damage, better search leaves the real problem in place. A lending shelf with a simple replacement agreement could test that explanation before anyone builds an app. If borrowers are comfortable with the arrangement and still struggle to locate available tools, the case for a directory gets stronger.

Bring evidence, correct the objection, accept the tradeoff, or set the idea aside. If you keep going, the final prompt should reflect your choice. Say **Draft now** to carry a remaining uncertainty into the prompt as an assumption or a check. **Expert challenge** gives a promising or disputed idea a deeper review.

For a decision record you can carry across models, the separate [Prompt Forge Harness](https://github.com/HarryBurd33/prompt-forge-harness) saves the interview locally, validates each review or draft, and exports the final prompt. It supports ordinary chat accounts through copy/paste, local model servers, and selected hosted APIs.

## Build a prompt with model assignments

```text
Use $prompt-forge to refine this idea: [your project]. Include the entire
project outline in the final prompt, broken into bounded tasks. Assign the
least costly qualified model and effort to each task, with dependencies,
acceptance checks, escalation conditions and checkpoint/handoff points.
Prompt only; do not start building yet.
```

This request settles the routing choice, so it will not ask you to opt in again. Without that choice, a substantial refined project gets one offer. You can decline, change the choice later, or say “draft now” to receive a provisional prompt without another question.

The receiving executor should verify its current model catalog, tools and cost evidence before dispatch. Exact model names come from that host; an unknown host receives provisional roles to resolve before execution. The plan includes review, retries and context-transfer overhead, so splitting a tiny task may cost more than keeping it together. It does not guarantee the globally cheapest result.

Checkpoints preserve completed work, artifacts, decisions, validation and the next bounded task before model, effort or worker changes. Actual switching requires supported controls and verified readback; an unsupported host receives a manual handoff. Generating the plan does not launch workers, authorize publication or permit paid API spending. Use the resulting prompt with an explicit build request when ready.

## Research and real files

For research, ask:

> Use $prompt-forge to refine a research brief for [question]. Set the source scope, date range, evidence standards, exclusions, and final format. Produce a standalone prompt for my chosen research-capable assistant; do not research yet.

Copy the prompt into a host with verified research tools, then explicitly ask that host to execute it. If a Deep Research skill or product mode is available there, select it using that host's supported control; Prompt Forge does not install or activate an unavailable mode. Return findings for targeted refinement when useful. A no-browsing host must identify missing source access.

For real files, specify the file rather than just the application: “an .xlsx workbook with named sheets and formulas” or “a one-page .docx memo.” Prompt Forge prepares the prompt; the receiving host supplies authoring, recalculation and rendering tools. See the actually generated [workbook](examples/workbook-prompt.md), [document](examples/document-prompt.md) and [research](examples/research-prompt.md) prompts.

The [capability audit and fresh-receiver tests](docs/CAPABILITY-AUDIT-2026-11-08.md) verify these bounded workflows. Those v0.3.0 results remain historical and do not replace the v0.4.0 routing checks.

## Install

Ask Codex:

```text
Use $skill-installer to install skills/prompt-forge from
https://github.com/HarryBurd33/prompt-forge.
```

Or extract [the complete skill ZIP](dist/prompt-forge-v0.6.0.zip) into `~/.agents/skills/`. The resulting path should be `~/.agents/skills/prompt-forge/SKILL.md`, with its references and template alongside it. For a project installation, use the project's `.agents/skills/` directory. These paths follow the [official OpenAI skills documentation](https://learn.chatgpt.com/docs/build-skills). If the skill does not appear, restart the host.

From a cloned repository, the safe install helper is:

```sh
python3 scripts/install.py --root ~/.agents/skills
```

Upgrading an unchanged Prompt Forge v0.2.0, v0.3.0, v0.4.0 or v0.5.0 in its existing root? Run `python3 scripts/install.py --root ~/.codex/skills --upgrade` (adjust the root to the actual installation). The helper verifies exact known hashes, backs up outside discovery, and refuses customizations.

Upgrading Adaptive Prompt Builder? Use `--migrate` and read [migration and rollback](docs/MIGRATION.md). Customized copies are preserved for a manual merge. The repository was renamed in place, preserving history and public visibility. `prompt-forge` is the canonical package, directory, and invocation name; the old name remains a generated standalone compatibility alias. Install one name, not both.

## Optional Codex recommendation rule

Skill metadata does not prove universal activation. To add a small recommendation rule to Codex's effective global instructions, after installing the skill:

```sh
python3 scripts/recommendation_rule.py install --codex-home ~/.codex
python3 scripts/recommendation_rule.py remove --codex-home ~/.codex
```

The helper selects nonempty `AGENTS.override.md` before `AGENTS.md`, preserves unrelated bytes, records private ownership and refuses duplicate, malformed or customized blocks. It renders `{{SKILL_PATH}}` in the bundled template to the installed `SKILL.md`. The rule recommends refinement once for material uncertainty, honors declines and explicit execution, and skips settled work. It does not launch an interview automatically. Inspect the host's effective instructions and test a fresh chat; project instructions and user requests can still govern. See [migration and rollback](docs/MIGRATION.md) for removal and limits.

## Use it

```text
Use $prompt-forge to refine this idea into a reusable prompt:
[your rough idea]. Ask focused questions, challenge weak assumptions,
and clarify the intended outcome, artifact format, and destination.
```

For example:

```text
Use $prompt-forge to refine a prompt for turning messy meeting notes into
an action tracker. Help me decide whether I need a document, an Excel
workbook, or GitHub issues. Produce the prompt first.
```

For Skill Forge:

```text
Use $prompt-forge to refine my checkpoint-skill idea into a standalone
prompt for Skill Forge. Clarify which usage signal is observable,
what can trigger saving, what must be preserved, and how resumption
will be verified. Do not build the checkpoint skill yet.
```

For an executable agent:

```text
Use $prompt-forge to refine a build prompt for Agent Forge: a manually
invoked inventory-reconciliation agent with a playbook, toolbox, bounded
retries and recovery. Produce the prompt first; do not build it yet.
```

For a focused improvement:

```text
Use $prompt-forge. Deeper, not bigger: investigate stale dashboard counts
using raw logs and code. Preserve the existing scope. Draft now.
```

Respond to each focused question and react to the draft. When a material gap remains, Prompt Forge should initiate a concrete follow-up, revise the prompt from your answer, and check again. A complete request can finish immediately; there is no fixed question count or required approval ceremony.

| Say | Effect |
| --- | --- |
| `Quick` | Resolve blockers and draft sooner. |
| `Thorough` | Explore material branches and failure cases. |
| `Expert challenge` | Stress assumptions with examples and alternatives. |
| `Draft now` | Stop questions for this turn; give a provisional prompt with assumptions. |
| `Skip` / `Use your judgment` | Label an assumption or delegate routine choices. |
| `Go deeper` / `Deeper, not bigger` | Name the omitted practitioner action, raw material, method/tool and independent evidence; turn useful findings into prompt actions without expanding scope. |
| `Actually, make the output an Excel workbook` | Update the prompt, examples, and checks; retain unaffected decisions. |
| `Save a brief` / `Resume from this brief` | Preserve or restore the latest draft, decisions, gaps, and next action. |
| `Finalize` / `Prompt only` | End the interview with remaining limitations made explicit. |
| `Now carry it out` | Execute the prompt within the available tools and authorization. |

A direct task such as “sort these names” should be performed directly. The skill should not turn it into an interview unless you request prompt refinement.

## Other hosts and limitations

Use the [first message](portable/start.txt) for one-chat setup, or paste the [extended instructions](portable/prompt-forge.md) and your idea together. The file includes the supporting guidance. Hosts supporting Agent Skills may load the complete skill folder using their own setup procedure. Prompt building has no script, paid API, or Skill Forge dependency.

Available tools determine whether a recipient can browse, create files, edit a cloud document, or publish to GitHub. A prompt cannot add those tools, guarantee automatic activation, or recover a brief that was never saved. Unknown inputs and tool limits should be explicit. Private interview state is separate from distributable skill files.

## Validation and maintenance

For v0.6.0, see the [matched Codex comparison](evals/v0.6.0/REPORT.md). Earlier live product results and the outstanding platform checks are recorded in the [v0.5.0 validation report](docs/VALIDATION-v0.5.0.md).

Previously, v0.4.0 passed all nine frozen routing/regression cases versus four for the prior version, independent source review, and 25 deterministic tests. See [v0.4.0 validation and limits](docs/VALIDATION-v0.4.0.md) and [routing foundations](docs/FOUNDATIONS-v0.4.0.md). This validates prompt construction, not actual model switching or measured savings.

Historically, v0.3.0 passed 19 matched behavioral cases (including four corrected fixture pairs), independent review, 22 filesystem tests and fresh native installation checks. See [v0.3.0 validation and limits](docs/VALIDATION-v0.3.0.md) and [foundations](docs/FOUNDATIONS-v0.3.0.md). Earlier reports below remain historical.

See the [requirements-to-evidence checklist](docs/REQUIREMENTS.md), [v0.2.0 validation](docs/VALIDATION-v0.2.0.md), [handoff](HANDOFF.md), and [foundations](docs/FOUNDATIONS.md). [v0.1.0 validation](docs/VALIDATION.md) and frozen evaluation records remain historical evidence, not claims about this release.

Maintenance uses Python 3.9+ and the standard library:

```sh
python3 scripts/package.py
python3 scripts/package.py --check
python3 -m unittest discover -s tests -v
```

GitHub Actions verifies the checked-in package on Linux and Windows. It runs the full maintenance suite on Linux and the packaging and default install-to-rule checks on Windows. The installation tests use temporary homes.

The canonical instructions generate the compatibility copy, both extended portable files, the short first message, ZIP, and checksums. [AGENTS.md](AGENTS.md) preserves the usage-saving and independent-evaluation policy. MIT licensed; the adapted Skill Forge example's notices remain in [LICENSE](LICENSE).

Recent evidence: [sessions 1–5 follow-up](docs/FOLLOWUP-VALIDATION-2026-11-11.md), including private cloud recalculation, a fresh GitHub receiver and bounded portability controls.
