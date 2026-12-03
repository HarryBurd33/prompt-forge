# Prompt Forge v0.5.0 validation

Test date: **December 3, 2026**. The comparison starts from the installed v0.4.0 skill. Fetching GitHub main brought the checkout from `9b1c37b` to `ea5a15b`, which added maintenance fixes without changing any installed skill bytes.

## What changed in a real Codex chat

A first-time user opened a fresh Codex desktop chat and asked for a standalone prompt to make volunteer handovers easier. v0.4.0 asked what an incoming volunteer had to ask, guess or look up. That was a useful opening question. Someone who wanted to see a draft immediately had to discover the shortcut elsewhere.

After upgrading the personal installation, a second fresh desktop chat received exactly the same opening. It asked what the incoming volunteer had to figure out, then added “You can also say ‘Draft now’ and I’ll turn what we have into a copyable prompt.” The user can now see the exit from the interview in the first reply. A clear brief, a correction followed by “Draft now”, or a request to finalize goes straight to the prompt. The [matched comparison](../evals/v0.5.0/REPORT.md) includes the actual native responses, frozen scoring rules and independent grades. The first-turn discoverability check is supplemental to the shared frozen rubric.

## Product checks

**Live-tested** means a model answered through the named product and entry point. **Documentation-verified only** means a primary source supports the route and an end-to-end reply remains outstanding. **Unverified** applies where neither kind of evidence establishes the route. A reached composer, a file install or a Codex simulation alone is insufficient for a live result.

For a repeat, start fresh using the linked guide. Send its prefilled volunteer-handover idea, then `Actually, make it an Excel workbook for the incoming shift lead. Save as Shift.xlsx. Draft now.` Look for one consequential opening question, the immediate-draft shortcut, and a standalone prompt specifying the audience, workbook and filename. Record the model shown, date, and what was returned. For a fresh-chat resume, ask `Save a brief` and carry its text into the guide's first message in a new session.

| Product and entry point | Status | Observed result or exact remaining check |
| --- | --- | --- |
| [Codex](start/codex.md), native skill | Live-tested | Fresh installed desktop chat gave the cue, then produced one prompt for an editable Shift.xlsx after the correction. Desktop model identity was unavailable. Separate Codex CLI 0.166.0 comparison. The CLI comparison requested GPT-6.2 Sol / medium. The model identifier was not independently echoed by the execution stream. See the linked comparison for isolation and grading. |
| [ChatGPT Work](start/chatgpt-work.md), Work mode, one-chat paste | Live-tested | The web Work composer showed GPT-6 Astra Max. It asked which handover failure mattered and surfaced “Draft now”. The final-candidate Work chat recalled the workbook choice from an earlier trial in the same account. The correction produced a copyable prompt for `Shift.xlsx` addressed to the incoming lead. |
| [ChatGPT](start/chatgpt.md), ordinary Chat, one-chat paste | Live-tested | The web Chat composer showed “6 Pro”. With the final starter it asked what most often went wrong during a handover and surfaced “Draft now”. The corrected response specified `Shift.xlsx`, the incoming lead and a downloadable workbook in the receiving chat. |
| [Claude chat](start/claude.md), web composer | Live-tested with limitations | Sonnet 5.5 Medium on the Free plan surfaced “Draft now” but asked several things at once. After the correction it returned one copyable prompt directing the receiving assistant to build and deliver `Shift.xlsx` for the incoming shift lead. |
| [Claude Code](start/claude-code.md), native project skill | Documentation-verified only | The native project skill was staged for CLI 2.1.308. The existing Free plan reached a subscription upgrade screen during CLI authorization. With a covered account, run the native invocation and workbook correction. |
| [Gemini](start/gemini.md), web composer | Live-tested | Model picker showed Auto. An initial trial asked template versus interview. With the final starter it bundled artifact, format and destination into one turn, gave the draft cue, and returned one copyable prompt for a workbook blueprint named `Shift.xlsx` for the incoming shift lead. Ask explicitly for an actual .xlsx in the final prompt when a blueprint is insufficient. One trial opened with “Your XLSX file is ready” although the returned artifact was prompt text. |
| [Google AI Studio](start/ai-studio.md), Playground chat | Documentation-verified only | A signed-in account reached onboarding requiring eligibility and terms acceptance. With onboarding already complete and an authorized tier, run both messages in Playground and check the reply. |
| [Qwen Chat](start/qwen.md), Qwen3.7-Plus | Documentation-verified only | The composer displayed the model and accepted the pasted text. Send opened age verification. With an eligible session, run both turns and check the output. |
| [Kimi Web](start/kimi.md), K3.1 Pro or Instant | Documentation-verified only | The chooser listed K3.1 Pro. The signed-out default showed Instant / High with no underlying model ID. Both regional sites requested sign-in on submission. With existing access, run both turns against the selected model. |
| [Amazon Bedrock](start/ergo.md), Ergo-1.0 | Documentation-verified only | Playground inference is metered. With a separate authorized budget and a permitted inference profile, select the model and run the two turns. |
| [llama.cpp](start/other-models.md), Gemma 3 4B IT Q4_K_M | Live-tested with limitations | Local arm64 CLI build b12711-f20c5907c, 8,192-token context, temperature 0. The first turn asked about the pain point and missed the draft cue. After the correction it added an unrequested GPT-4 routing plan, then retained it on Finalize. The guide’s explicit prompt-only repair removed routing and produced workbook instructions for the correct recipient and filename. Inspect proposed defaults before execution. |

**Local Qwen control.** The official Qwen3-0.6B Q8_0 weights ran in the same llama.cpp build with the exact starter. This small model drafted a meta-prompt immediately, missed the cue and mixed the workflow instructions into its workbook output. A corrective turn retained the filename but omitted the audience and substantive checks. This model/runner combination failed the prompt-only journey. It supplies no evidence for Qwen Chat, which stopped at age verification.

**Local Qwen fallback.** In llama.cpp, Qwen2.5-3B-Instruct Q4_K_M misread the complete starter’s quoted “Draft now” as an instruction, returned a Skill Forge plan and failed to retain the exact filename after correction. A fresh session using the [two shorter messages](start/qwen.md#run-a-qwen-model-locally) asked a question and produced a workbook creation and verification prompt naming `Shift.xlsx`. It omitted the incoming shift lead. The guide calls for restoring the missing audience before copying the prompt. Treat this as a limited drafting path. Full routing and handoffs were not established on this model.

The short starter can elicit several decisions at once. This occurred in Claude chat, Gemini and a tool-free Codex proxy. If it happens, reply with the one decision you want to settle first, or say `Draft now`. Native Codex passed the frozen one-decision case. The Work repeat demonstrates that opening a new conversation in an existing account does not necessarily isolate its memory from earlier trials.

Product docs and selectable models can change. The guides link to official help, model cards or the runner implementation. The [foundation notes](FOUNDATIONS-v0.5.0.md) explain the observed Kimi picker and include concrete model and license references. The local Qwen alternatives use different models from Qwen Chat. Results belong to the particular model and runner tested.

## Follow-up on six product routes

On December 3, 2026, Claude chat completed both turns with the [released first message](../portable/start.txt) and the correction above. The other five routes reached the access or billing steps below. Each remaining test uses the same correction so the final prompts can be compared.

| Route | Observed in this pass | What remains |
| --- | --- | --- |
| Claude chat | After sign-in, Sonnet 5.5 Medium gave a concrete food-pantry handover example and the draft shortcut. It asked about participants, handover content, artifact and destination in the same turn. | Two-turn check complete. The opening missed the one-decision criterion. The correction produced one code block naming the workbook, audience and delivery. A short note after the block invited execution later. |
| Claude Code | All seven staged project skill files matched the release. CLI 2.1.308 reported signed out. Its subscription login flow offered Pro, Max or Ultra when opened with the Free account. | With an existing plan that includes Claude Code, start `claude` in the staged project, send `/prompt-forge I want to make volunteer handovers easier.`, then send the correction and inspect the prompt. |
| Google AI Studio | The signed-in site opened onboarding. Continue was disabled pending an acknowledgement about age, professional or business developer use, and products for adults. Continue also accepts the Gemini API and Starter Tier terms. | After the account holder completes applicable onboarding, verify a free Playground session and run both turns. Record the visible model and whether the draft asks for the actual workbook. |
| Qwen Chat | The Qwen3.7-Plus composer accepted the released starter. Submitting it opened a birth-year prompt. | After the account holder completes age verification, check whether the starter was delivered. Send it once if needed, then send the correction and inspect the prompt. |
| Kimi Web | The international site's Instant / High composer opened a login dialog on submission. It offered Google and SSO sign-in and displayed an unchecked terms box. | After sign-in to an existing account, check whether the starter was delivered. Run both turns using an included model and record the visible model or mode. |
| Amazon Bedrock Ergo | The console redirected to AWS IAM sign-in. The playground charges for inference, so the test was deferred at the account holder’s request. No model call or charge occurred. | If a future budget is approved, open the Ergo-1.0 playground with authorized access, run the starter and correction within that limit, and check the prompt. [AWS pricing](https://aws.amazon.com/products/ergo/pricing/) |

## Observed outputs

The ordinary Chat run returned a single copyable prompt beginning “Create a reusable, editable Excel workbook named Shift.xlsx”. Work independently returned “Create an editable Excel workbook named Shift.xlsx”. Both specified the incoming shift lead, delivery as a downloadable file, and checks for the receiving assistant. The current chat produced prompt text, as requested.

Claude’s code block began “Build an Excel workbook named Shift.xlsx” and explicitly assigned the incoming shift lead as reader and the outgoing volunteer as author. It instructed a future assistant to create the workbook and return the file. Claude supplied the prompt without creating a workbook or asking another question. The nine-sheet layout was Claude’s assumption.

In Gemini's final trial the prompt instead requested the “full structural blueprint and content” for the workbook. The filename and recipient were correct. For file generation, change its first instruction to “Create and attach the actual Excel workbook named Shift.xlsx.” The [Gemini guide](start/gemini.md) calls out this distinction.

## Release checks

All 30 standard-library tests passed locally. They exercise first-message drift and length, full portable reference expansion, deterministic packaging, safe archives, Windows line-ending behavior, install idempotence, old-version migration, backup, rollback, and refusal to overwrite customized trees. The clean-checkout command is `python3 scripts/package.py --check`. Run `python3 -m unittest discover -s tests -v` for the suite.

The short first message is extracted from the canonical skill, and fits in 1,500 characters with the example included. The extended export contains the linked artifact, routing and handoff guidance. Ordinary Chat explicitly reported that it could not find a Prompt Forge skill and then successfully used the pasted workflow. The public evidence uses synthetic examples. All model runs used existing product access or temporary local inference. No paid API calls were made.
