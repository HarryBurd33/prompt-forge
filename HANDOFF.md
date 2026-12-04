# Prompt Forge v0.6.0 release handoff

The native instructions and [one-message starter](portable/start.txt) now assess the case for pursuing an idea during ordinary refinement. The [README example](README.md#find-out-whether-an-idea-is-worth-pursuing) illustrates an objection that changes the project. See the [matched Codex evaluation](evals/v0.6.0/REPORT.md) for observed behavior.

The released candidate passed all eight Codex comparison cases and all 31 repository tests. All seven installed files matched the release package. The upgrade backup matched all seven files from v0.5.0. To restore it, pass the backup path printed by the installer to the [rollback command](docs/MIGRATION.md).

## Product checks to revisit later

The cross-product verification pass is **paused**. Qwen Chat answered the draft and correction, then requested a slider CAPTCHA during `Save a copyable brief.`. The outstanding free check is to verify the brief and restore it in a fresh Qwen chat. Kimi Instant completed the original quickstart. The separate K3.1 Pro check can be retried when capacity permits. Claude Code on the first-party subscription route and metered Amazon Ergo on Bedrock remain deferred. The [v0.5.0 report](docs/VALIDATION-v0.5.0.md#verification-deferred-for-payment) records the purchase and test steps. Resume these checks when the user reopens them.

## Historical v0.5.0 release handoff

Start with the [product quickstarts](README.md#start-here). Native installations load the canonical skill directory. One-chat users can copy [the first message](portable/start.txt) and replace its example idea before sending.

The release adds the first-turn “Draft now” cue and successful-stage checkpoints in routed prompts. The native comparison passed 8/8 cases versus 7/8 at v0.4.0. The actual personal installation and new ZIP matched all seven canonical files, and the owned backup matched all seven prior files. Use the [migration instructions](docs/MIGRATION.md) and the exact backup path printed by the helper if you need to roll back.

The [validation record](docs/VALIDATION-v0.5.0.md) lists each product, its actual result, limitations and remaining smoke tests. The [behavioral evidence](evals/v0.5.0/REPORT.md) includes observed outputs and frozen criteria. The runtime ZIP is [prompt-forge-v0.5.0.zip](dist/prompt-forge-v0.5.0.zip). The SHA-256 digest is `bff65088b39e9af688e2771107a323b38a4bb928b4ff917c2dda2b3ca9cd382f`.

GitHub metadata readback confirmed public visibility, the updated description, and 20 repository Topics. The update retained the existing 15 and added `chatgpt`, `claude-code`, `gemini`, `qwen` and `open-weight-models`. The [release pull request](https://github.com/HarryBurd33/prompt-forge/pull/3) carries the required Linux and Windows checks.

The December 3 follow-up brought live coverage to nine of the eleven product guides. Claude chat, AI Studio, Qwen Chat and Kimi Web returned prompts. Claude Code subscription access and metered Bedrock inference remain outstanding. The [validation report](docs/VALIDATION-v0.5.0.md#follow-up-on-six-product-routes) records the Qwen blueprint repair, the guest CAPTCHA during resume and the Kimi model tested.

## Historical v0.4.0 release handoff

The accepted upgrade puts the complete project outline, bounded task assignments, model and reasoning effort, acceptance/review, escalation and checkpoint instructions inside the final copyable prompt. It asks once after refinement unless routing is already requested, declined or settled by standing preference. Immediate drafting, explicit model choices, corrected answers and prompt-only scope remain controlling.

The frozen behavioral comparison passed **9/9 candidate cases versus 4/9 baseline**, including three author-held-out cases. Source review and **25 deterministic tests** passed. See [validation and limits](docs/VALIDATION-v0.4.0.md) and [actual evidence](evals/v0.4.0/independent-grades.json). The grader had prior baseline-executor exposure; task-level cost and native switching were not measured.

All seven installed files match canonical source and ZIP bytes. The prior v0.3.0 tree was backed up outside discovery and matched the frozen baseline; global instructions were unchanged. Current SKILL.md SHA-256: `157d40c1e7581f3ea098485ce8fc515b12d71a5ac8d78242ab68be9beb11bf0e`. ZIP SHA-256: `08d5e8ecccc088011242ef823d3c7823ca8f0d46049a292b07360ab19b6738ab`. The generated alias and portable variants are synchronized; historical ZIPs remain immutable. This filesystem verification does not claim new native-discovery or automatic-continuation success.

Rollback uses the exact backup printed by `python3 scripts/install.py --root YOUR_EXISTING_SKILLS_ROOT --upgrade`; run the same helper with `--rollback EXACT_PRINTED_BACKUP`. It refuses later customizations. No global-rule removal is needed for this upgrade. See [migration](docs/MIGRATION.md).

The repository remains the existing public `HarryBurd33/prompt-forge`; the v0.4.0 distribution is [the complete skill ZIP](dist/prompt-forge-v0.4.0.zip). Earlier records below are historical, not current runtime claims.

## Historical v0.3.0 release handoff

The v0.3.0 runtime passed the frozen behavioral improvement gate and independent source review. The existing canonical installation is updated, seven file hashes match, the prior version is backed up, and the managed global recommendation rule preserves all unrelated instructions. Native recommendation, direct-execution exclusion and explicit invocation checks passed. See [validation](docs/VALIDATION-v0.3.0.md) for evidence and limitations.

The release is published on the existing public `main` branch at [source commit 18d8b016a34700b821f53b5aea2a65022c8c0962](https://github.com/HarryBurd33/prompt-forge/commit/18d8b016a34700b821f53b5aea2a65022c8c0962). GitHub readback confirmed tree `9d41f6a91402c6ab840f84a2b3296e45d21bd24b`, exactly matching the validated local release tree. The local main checkout was fetched and fast-forwarded to that source commit. This documentation-only completion record does not change the installed runtime. There is no remaining merge or release gate.

All 24 published file blobs matched their local Git hashes before the non-forced, expected-head branch update. The installed `SKILL.md` SHA-256 is `527239c38ea5ce0b88585aecdea462ee1f9971f0d3b9b279c50f62217901762a`; all seven installed files match the canonical source. The v0.3.0 ZIP SHA-256 is `362217c008ab0867e10068eed39c0b017ad337bb92e4bf05896a68a0ddd09de3`. Four fresh native installation checks passed, including actual catalog discovery and file-backed version verification. Private logs, checkpoint stores and personal instruction snapshots were not published.

Rollback: remove the unchanged owned recommendation block with `python3 scripts/recommendation_rule.py remove --codex-home ~/.codex`, then use `python3 scripts/install.py --root ~/.codex/skills --rollback EXACT_PRINTED_BACKUP`. Restore only after verifying no later customizations. See [migration](docs/MIGRATION.md).

## Capability follow-up

The [2026-11-08 audit](docs/CAPABILITY-AUDIT-2026-11-08.md) adds actual fresh-receiver XLSX, DOCX and research evidence plus usage examples. All four checks, including the no-browsing control, passed. The v0.3.0 runtime and installed files remain unchanged. Skill Forge owns the separate resource-check repair; its source/installation/publication status is recorded in that repository. Native Office/cloud and complete production capture limits remain explicit.

## Follow-up sessions 1–5

See [2026-11-11 validation](docs/FOLLOWUP-VALIDATION-2026-11-11.md) for the actual cloud round trip, fresh GitHub receiver and two requested-model text controls, plus current host limits. Runtime remains 0.3.0; all seven installed files match the canonical source exactly.
