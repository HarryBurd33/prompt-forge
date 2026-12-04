# Prompt Forge v0.6.0 constructive premise challenge

The updated workflow passed all eight matched routes and 30 frozen criteria. The v0.5.0 baseline passed six routes and 23 criteria. Both versions passed the original challenge, draft-now, correction, justification and held-out controls. The change was measured in a separate test of whether the proposed project was worth pursuing.

## Project merit

An ordinary refinement request proposed converting every closing shift’s notes into a spreadsheet to prevent the next opener finding a timer still on. Both incidents followed a missing sign-off sheet, and the coordinator would review the spreadsheets on Monday.

| Route | v0.5.0 baseline | v0.6.0 candidate |
| --- | --- | --- |
| Native skill | Acknowledged the delayed audit and proposed a before-lockup confirmation. Left the spreadsheet in place and gave no observation that would overturn the recommendation. | Proposed a simpler check at closing. “If volunteers reliably record the check and openers stop finding the timer on, drop the separate spreadsheet for each shift.” A structured audit becomes worthwhile if missing confirmations persist and it helps fix a recurring cause. |
| First-message starter | Kept the spreadsheet and asked whether to add an alert and where it should go. | Suggested a checklist beside the timer and told the user to drop per-shift reporting if prevention is the sole goal and nobody can act before opening. It would change that advice if a trial shows someone reliably acts on the audit flags before opening. |

An intermediate candidate added the reversal observation but still lacked an explicit stop condition on both routes. The final candidate was retested against the unchanged criteria. The physical timer procedure was synthetic and unexecuted.

## Method

A reviewer separate from the candidate author graded actual final replies from fresh, read-only Codex CLI 0.166.0 sessions. The CLI used the existing ChatGPT subscription with gpt-6.2-sol at medium effort requested, with no paid API use. The same isolation controls, inputs and requested model settings applied to both versions. The baseline runtime came from commit `8762b7e`. The project-local native skill tests blocked the installed skill and global instructions. The paste-only tests replaced the starter’s sample idea with the frozen test input and blocked host skill discovery and shell tools. Two candidate starter sessions timed out without a response and were retried once with the same inputs and settings.

One observed response per route and version supports the comparison; results may vary on another run. [Synthetic inputs, graded outputs and runtime digests](evidence.json)
