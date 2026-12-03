# Prompt Forge in Kimi

Open [Kimi Web](https://www.kimi.ai/) outside mainland China or [Kimi in mainland China](https://www.kimi.com/), then sign in to your existing account and start a new chat. In the model picker above the input box, choose **K3.1 Pro** if your plan includes it. For a quick first pass, you can use **Instant** if available. The signed-out browser showed **Instant** with **High** effort and gave no underlying model name. This route uses chat and your existing usage allowance. [K3.1 Pro in Kimi Web](https://www.kimi.ai/ai-models/kimi-k3-1-pro) · [Kimi membership plans](https://www.kimi.ai/membership/pricing?from=footer_nav).

## Start with an idea

1. Paste the entire [first message](../../portable/start.txt) in the new session. Try the prefilled volunteer-handover idea or replace the final line with your own. Send the whole message once.
2. For the prefilled idea, expect one focused question and a cue that you can say `Draft now`. Answer with the detail that matters. Use this reply to try an immediate correction and draft.

   > Actually, make it an Excel workbook for the incoming shift lead. Save as Shift.xlsx. Draft now.

3. Review the draft for the Excel format, filename, and audience. Continue refining if needed, then send `Finalize. Prompt only.` Copy the resulting text to your chosen destination. When you want to create the workbook, send the prompt to a receiving assistant that can create Excel files and explicitly ask it to execute.

## Resume

Reopen the same session, or ask `Save a copyable brief.` and save the reply. For a new session, paste the first message with its final idea line replaced by `Resume from this brief:` followed by your saved brief. Kimi’s chat supports file uploads, and its Quick prompts can store reusable text. Its Agent workflows support skills. This quickstart works through the chat composer. [Kimi features](https://www.kimi.com/en/help/new-user-guide/overview) · [Kimi skills](https://www.kimi.com/en/help/plugins-and-skills/what-are-skills).

## Live check

On December 3, 2026, a signed-in Kimi chat using **Instant · High** asked about the artifact and destination and offered **Draft now**. It produced a nine-sheet workbook prompt, but referred to its own community-garden example as though the user had supplied it; treat invented examples as model text, not user context. A fresh chat on **Instant · Standard** resumed the brief and finalized a prompt that retained the incoming-shift-lead audience and `Shift.xlsx` filename. The underlying model ID was not visible. A separate attempt on K3.1 Pro at High effort returned a capacity notice offering priority to subscribers. Instant completed the quickstart with the available account. See the [validation record](../VALIDATION-v0.5.0.md).

If Kimi sign-in is unavailable in a future session, paste the same first message into [another available runner](other-models.md). Treat that runner's result separately; it does not establish Kimi behavior.
