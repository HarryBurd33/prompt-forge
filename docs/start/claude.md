# Claude chat quickstart

Sign in to [Claude](https://claude.ai/new) and open **New chat**. Claude is the chat product. The model picker identifies the model answering. Paste the starter into the ordinary composer. If you use Projects, project instructions and knowledge files can persist across project chats. Eligible accounts can also upload a custom skill as a ZIP with its skill folder inside. The one-chat route below needs only the composer. [Projects](https://support.claude.com/en/articles/9517075-what-are-projects) · [Custom skill packaging and upload](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)

Open the [first-message text](../../portable/start.txt). On GitHub, choose **Copy raw file**. Paste it into the empty composer and send once. Leave the final volunteer-handover line intact for this example, or replace it with your own idea before sending.

## Refine and finish

For the sample idea, expect a question about the handover and a **Draft now** shortcut. Answer the decision that matters most; in the live check, Claude bundled several questions into its opening. To test a correction and get a draft immediately, send:

> Actually, make it an Excel workbook for the incoming shift lead. Save as Shift.xlsx. Draft now.

Check the copyable prompt for the workbook format, `Shift.xlsx`, and the incoming shift lead. Use `Finalize. Prompt only.` when the prompt is ready. To make the workbook later, paste the finished prompt into an assistant with file tools and ask it to carry it out.

**Resume elsewhere.** Before leaving an unfinished interview, say `Save a brief` and copy the reply. In a fresh chat, replace the example idea at the end of the starter with that brief and send the combined message. The live check retained the brief's scope after resuming. For a longer interview with the complete reference material, paste the [extended instructions](../../portable/prompt-forge.md) and your idea or brief together.

## Live check

On December 3, 2026, Claude chat completed the first-message, correction, save-brief and fresh-chat resume flow. The resumed brief retained scope. When given `Finalize. Prompt only.`, Claude still added a sentence before its copyable prompt block. If you need prompt-only text, copy the block; if necessary, ask again: `Return exactly the standalone prompt and nothing else.` See [product test results](../VALIDATION-v0.5.0.md). If you cannot sign in to Claude, the [ordinary ChatGPT guide](chatgpt.md) uses the same first message.
