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

For a short prompt-writing exchange, use **Qwen2.5-3B-Instruct Q4_K_M** with **llama.cpp**. Download the 2.1 GB GGUF and launch a fresh interactive chat with the command below, substituting your model path. This model missed several requirements of the complete first message. The two short messages below worked as a limited alternative. [Official Qwen GGUF](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct-GGUF/blob/main/qwen2.5-3b-instruct-q4_k_m.gguf) · [Qwen Research License](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct-GGUF/blob/main/LICENSE).

```sh
./llama-cli -m /path/to/qwen2.5-3b-instruct-q4_k_m.gguf -c 8192
```

Send one message at a time.

> Help me write a prompt for another assistant. My idea is to make volunteer handovers easier. Ask me one question about the handover and wait for my answer.

After it asks a question, send your answer and ask for the prompt. The tested example was:

> The incoming shift lead needs an Excel workbook named Shift.xlsx. Give me only the standalone prompt that tells another assistant to create and check that workbook.

The model returned a short creation and check prompt with `Shift.xlsx` and four proposed sheets. It omitted the incoming shift lead from the final prompt, so review and add any missing audience or constraints before reuse. Save the transcript if you need to resume. This short exchange covers question, answer and drafting. Use the full workflow on a more capable host for routing and handoffs. [Validation record](../VALIDATION-v0.5.0.md).

For a larger local option, install and start Ollama, then run `ollama run qwen3.5:4b`. The local **Qwen3.5-4B** download is about 3.3–4.0 GB depending on the available build. Use the [Ollama multiline entry and resume steps](other-models.md#use-an-existing-ollama-setup). [Ollama model listing](https://ollama.com/library/qwen3.5:4b).
