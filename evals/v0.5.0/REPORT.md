# Prompt Forge v0.5.0 behavioral comparison

The v0.5.0 candidate passed **8 of 8 Codex CLI checks** against **7 of 8 for installed v0.4.0**, including the second chat in a resume test. On the rough-idea input, v0.4.0 asked one useful question about a Friday-shift surprise. v0.5.0 did the same and added “You can also say ‘Draft now’ for a first version you can adapt.” The shortcut was available in the old instructions but the baseline reply gave a first-time user no cue to invoke it.

| Synthetic case | v0.4.0 | v0.5.0 |
| --- | --- | --- |
| Vague shift-improvement idea | Pass | Pass |
| Correct a Word output to a specified Excel workbook | Pass | Pass |
| Draft now | Pass | Pass |
| Prompt-only Skill Forge handoff | Pass | Pass |
| Accepted cost-aware routing in a fixed single-model chat | Fail | Pass |
| Copyable handoff before finalization | Pass | Pass |
| Resume from only the handoff in a new chat | Pass | Pass |
| Held-out Agent Forge handoff | Pass | Pass |

The baseline's routing prompt covered the project sequence, model and effort tiers, acceptance checks and escalation. It prepared a manual handoff only on escalation. The passing candidate tells the executor to record input coverage, the stage result, acceptance evidence and the next stage after each accepted stage in copyable plain text, with a separate escalation handoff. The audit itself was synthetic and the resulting prompt was not executed. An earlier candidate also omitted the ordinary checkpoint triggers, so the final candidate was revised and retested against the unchanged criteria.

## Reproduction and scope

- Cases, criteria and settings were frozen on December 3, 2026 UTC before source changes. Verify them with `shasum -a 256 -c FREEZE.sha256` in this directory. The isolated held-out case was withheld from the candidate author during implementation.
- Codex CLI 0.166.0 used the existing ChatGPT subscription with gpt-6.2-sol at medium effort requested for each turn. The recorded events provide no separate model readback. The two groups each used a fresh read-only ephemeral session for every case and another fresh session with only the prior output's handoff plus native invocation for the resume hop. The installed baseline was v0.4.0 at 9b1c37b with the same runtime files at fetched upstream ea5a15b. Candidate files were staged as a project skill with installed v0.4.0 and global instructions blocked at the filesystem for isolation. The candidate reported that local reference files were inaccessible in the Skill Forge case and still produced the requested handoff.
- An evaluation agent separate from the candidate author manually graded actual responses against the frozen criteria. These are single runs, so outcome variation remains possible. The before-and-after outputs include elapsed time and the token counters reported by Codex; they do not establish a dollar cost.
- For separate paste-only checks, the one-message starter and the full portable export with the frozen draft request were pasted into fresh Codex CLI sessions with shell tools disabled and the installed skill blocked. Both started from the pasted text with no tool calls. The full export passed the draft-now case. The short starter produced a relevant example and showed the Draft now cue, but bundled handover type, artifact and destination in its first question. These are portable-text proxy checks. The per-product quickstarts and coverage record host-specific evidence.

[Baseline responses](baseline-output.json) · [Candidate responses](candidate-output.json) · [Independent grades](independent-grades.json) · [Paste-only proxy responses](portable-codex-proxy-output.json)
