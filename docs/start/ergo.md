# Prompt Forge with Amazon Ergo

**Amazon Ergo-1.0** is the text model. **Amazon Bedrock** is the managed runner. Use an AWS account and identity permitted to invoke the model in a supported Region. Ergo uses US Geo or Global cross-Region inference. Playground runs are metered, so confirm an authorized budget before choosing **Run**. [Ergo-1.0 model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html).

## Start with an idea

1. In the [Amazon Bedrock console](https://console.aws.amazon.com/bedrock/), open **Model catalog**, select **Amazon Ergo-1.0**, and open its chat/text playground. Choose the supported cross-Region inference option offered by your account. [Bedrock model access](https://docs.aws.amazon.com/bedrock/latest/userguide/model-access.html).
2. Paste the entire [first message](../../portable/start.txt) in the text input of a fresh chat. Try the prefilled volunteer-handover idea or replace the final line with your own. Run it once. For the prefilled example, expect one focused question and a cue that you can say `Draft now`.
3. Reply in the same chat. Use this reply to try an immediate correction and draft.

   > Actually, make it an Excel workbook for the incoming shift lead. Save as Shift.xlsx. Draft now.

4. Check that the draft requests `Shift.xlsx` for the incoming shift lead. Continue refining if needed, then send `Finalize. Prompt only.` Copy the standalone prompt. Use it with a receiving assistant that can create Excel files and ask it to execute when ready.

## Resume

While the chat is open, ask `Save a copyable brief.` and save the reply locally. To resume in a new playground chat, paste the first message with the last idea line replaced by `Resume from this brief:` followed by your saved brief.

## Check this route

With authorized Bedrock access and budget, run the prefilled example and steps 2–4 in a fresh Ergo-1.0 session. Check the opening question and cue, corrected standalone draft and final prompt. Record the exact model label, Region, profile and date in the [validation record](../VALIDATION-v0.5.0.md).

If Bedrock access is unavailable, use the [same first message in a local chat](other-models.md) to exercise the workflow with another model. For Ergo itself, Amazon publishes the smallest checkpoint, `Amazon-FMR/Ergo` MXFP4, as a 626 GB download for compatible vLLM or SGLang deployments. [Weights and supported runners](https://huggingface.co/Amazon-FMR/Ergo) · [Amazon Ergo Open-Weights License](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0-license.html).
