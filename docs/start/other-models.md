# Prompt Forge with another open-weight model

This example uses **Gemma 3 4B IT**, an instruction-tuned model, with **llama.cpp**, a local runner. Get a prebuilt CLI for your system and download the **Q4_K_M** text model file. Allow space for the roughly 2.5 GB model file and enough memory for the model and conversation. Once downloaded, inference runs locally. [llama.cpp releases](https://github.com/ggml-org/llama.cpp/releases) · [Quantized model file](https://huggingface.co/ggml-org/gemma-3-4b-it-GGUF/blob/main/gemma-3-4b-it-Q4_K_M.gguf) · [Gemma terms](https://gemma.ai/resources/terms/).

## Start with an idea

1. Save the entire [first message](../../portable/start.txt) as `start.txt`. Try the prefilled volunteer-handover idea or edit the final line. Open a terminal in the extracted llama.cpp CLI folder and adjust the two paths below to point to your model and first message.

   ```sh
   ./llama-cli -m /path/to/gemma-3-4b-it-Q4_K_M.gguf -f /path/to/start.txt -c 8192
   ```

2. The CLI uses the file as the first turn. For the prefilled idea, expect one focused question and a cue that you can say `Draft now`. Wait for the next input prompt before replying. [llama.cpp CLI guide](https://github.com/ggml-org/llama.cpp/tree/master/tools/cli).
3. Answer in the same session. Use this reply to try an immediate correction and draft.

   > Actually, make it an Excel workbook for the incoming shift lead. Save as Shift.xlsx. Draft now.

4. Read the draft and check for the corrected format, filename and audience. Continue refining if needed, then send `Finalize. Prompt only.` If the sample still includes an unrequested model assignment or a closing question, try the follow-up below. Copy the standalone prompt into a file or a receiving chat. When ready, explicitly ask a receiving assistant with file tools to create the workbook.

   > Routing is declined. Output only the standalone prompt for another assistant to create Shift.xlsx for the incoming shift lead. It must start with “Create an editable Excel workbook named Shift.xlsx”. Include the workbook content and checks. End at the last instruction with no closing question or task table.

## Resume or change models

Ask `Save a copyable brief.` and save the reply to a local text file. Replace the last idea line in the first message with `Resume from this brief:` and your saved text. Launch a fresh session with this new first-message file as the `-f` argument. Use the [extended instructions](../../portable/prompt-forge.md) for complex routing and manual handoffs, if the model and context window can handle the longer text.

To adapt the route, pick a compatible instruction-tuned GGUF with its own chat template. Replace the model path after `-m`, verify the runner’s model label, and repeat the smoke test in a fresh session. If the model loses early instructions, raise the context size within your hardware limits or resume from a shorter brief. If it misses the workflow itself, try an instruction-tuned model that handles the smoke test.

## Use an existing Ollama setup

Run `ollama run hf.co/ggml-org/gemma-3-4b-it-GGUF:Q4_K_M` in a terminal, or substitute a documented model tag such as `qwen3.5:4b`. At the chat prompt, wrap the entire first message or resume message in triple double quotes (`"""`) to send it as one multiline turn. [Ollama entry on the model card](https://huggingface.co/ggml-org/gemma-3-4b-it-GGUF) · [Ollama multiline input](https://docs.ollama.com/cli#multiline-input) · [Ollama GGUF import](https://docs.ollama.com/import).

## Check this route

Run steps 1–4 with the prefilled example. Then save a brief, open a fresh session and verify that the resumed prompt retains `Shift.xlsx` and the incoming shift lead. The live llama.cpp test confirmed that Gemma 3 4B IT carried the corrected filename and audience into its draft, then produced a standalone prompt after the explicit follow-up. The initial interview cue and draft behavior had gaps. See the [validation record](../VALIDATION-v0.5.0.md) for the exact settings and results.
