# Prompt Forge in Qwen Chat

Open [Qwen Chat](https://chat.qwen.ai/) and use your existing account. Qwen Chat is the browser product. **Qwen3.7-Plus** is the model shown in its picker when this guide was checked. If the site asks for age verification, complete it before you start the chat. If the model label differs, use an available chat model and record its displayed name when testing.

## Start with an idea

1. In a fresh chat, paste the entire [first message](../../portable/start.txt). Try the prefilled volunteer-handover idea or replace the final line with your own. Send the whole message once.
2. For the prefilled idea, expect one focused question and a cue that you can say `Draft now`. Answer with the detail that matters. Use this reply to try an immediate correction and draft.

   > Actually, make it an Excel workbook for the incoming shift lead. Save as Shift.xlsx. Draft now.

3. Check that the response gives you a standalone prompt specifying `Shift.xlsx` and the incoming shift lead, with any assumptions labeled. Continue refining if needed, then send `Finalize. Prompt only.` Copy the prompt into a file or a fresh chat. Ask that receiving assistant to execute it when you want the workbook created.

## Resume

Reopen the same chat, or ask `Save a copyable brief.` and save the reply. In a fresh chat, paste the first message with its final idea line replaced by `Resume from this brief:` followed by your saved brief. [Extended instructions](../../portable/prompt-forge.md) are available for more detailed refinement and handoffs.

## Check this route

The signed-out browser reached age verification after Send on December 3, 2026. Once your account is ready, run steps 1–3 with the prefilled example. Check the question and cue, the immediate draft with the corrected format and filename, and the final single prompt. Record the displayed model and date in the [validation record](../VALIDATION-v0.5.0.md).

## Run a Qwen model locally

For a lightweight local test, use **Qwen3-0.6B Q8_0** with **llama.cpp**. Download the 639 MB GGUF and use the [local CLI steps](other-models.md#start-with-an-idea) with `Qwen3-0.6B-Q8_0.gguf` as your model file. This model ran the prefilled test and retained the corrected workbook filename and audience, but skipped the opening question and cue and failed to produce a complete standalone workbook prompt. Use the browser route or try a stronger local model if you encounter those gaps. [Official Qwen GGUF](https://huggingface.co/Qwen/Qwen3-0.6B-GGUF).

For a larger local option, install and start Ollama, then run `ollama run qwen3.5:4b`. The local **Qwen3.5-4B** download is about 3.3–4.0 GB depending on the available build. Use the [Ollama multiline entry and resume steps](other-models.md#use-an-existing-ollama-setup). [Ollama model listing](https://ollama.com/library/qwen3.5:4b).
