# Google AI Studio quickstart

Open [Google AI Studio](https://aistudio.google.com/) with a Google account that has completed onboarding. **Playground** opens a new chat prompt. Select a Gemini text model on a tier you are authorized to use. Leave **Run settings → System Instructions** empty for this one-chat example. The same panel supports reusable system instructions for a saved prompt. Use the chat input and **Run** for each turn. [Google’s AI Studio quickstart](https://aistudio.google.com/docs/ai-studio-quickstart)

Open the [first-message text](../../portable/start.txt). On GitHub, choose **Copy raw file**. Paste it into the empty composer and send once. Leave the final volunteer-handover line intact for this example, or replace it with your own idea before sending.

## Refine and finish

For the sample idea, expect one focused question about the handover and a **Draft now** shortcut. Answer in your own words. To test a correction and get a draft immediately, send:

> Actually, make it an Excel workbook for the incoming shift lead. Save as Shift.xlsx. Draft now.

Check the copyable prompt for the workbook format, `Shift.xlsx`, and the incoming shift lead. Use `Finalize. Prompt only.` when the prompt is ready. To make the workbook later, paste the finished prompt into an assistant with file tools and ask it to carry it out.

**Resume elsewhere.** Before leaving an unfinished interview, say `Save a brief` and copy the reply. Open a separate temporary tab/chat and replace the example idea at the end of the starter with that brief. Keep the original chat open until you have copied any needed prompt; do not discard unsaved work. The next question should address the remaining decision. For a longer interview with the complete reference material, paste the [extended instructions](../../portable/prompt-forge.md) and your idea or brief together. The live check dismissed an optional Google Drive connection request and continued in chat; Drive access is not needed for this route.

## Live check

On December 3, 2026, **Gemini 4 Hydrogen** at **High** effort returned a standalone prompt specifying an actual three-tab `.xlsx` workbook for `Shift.xlsx`. No API key was linked. The test used the Playground’s free access. This was prompt drafting; the workbook itself was not created in AI Studio. See [product test results](../VALIDATION-v0.5.0.md). If onboarding or your account's access blocks Playground, use the [Gemini chat guide](gemini.md) with the same first message.
