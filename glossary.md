## LLM - Large Language Model, is the brain of the Agent which is the main reasoning engine behind the agent.

## Agent - Agent is an application which performs an action on its own repeatedly with the help of LLM, tools use, memory etc., until the goal acheived.

## Token - Every input messages to LLM or output messages from LLM are converted into tokens. LLM consumes input token and predict the next token.

## System Prompt - It is a rule that agent should follow every single time.

## Context window - It contains all the conversation happened between the user and the assistant(LLM), basically it is the history of the messages sent to the LLM and the output sent by the LLM.

## trace - the .jsonl file in the results folder created on Day 3 which shows the trace of input request, error and output messages of each call to the LLM

## messages - It is basically contains an input prompt given by the user and also the output messages from the assistant. So it contains the history of conversation since the API is stateless we need to send every messages of the converstion every single time.

## prompt - It is basically an input message given by the user.

## max_tokens - It is a maxium output token allowed to send from the LLM.

## stop_reason - It is a metadata which tells the turn has to be continue or end also it show the status of cut_off if the token exceeded.

## usage.input_tokens - It shows how much input tokens consumed on the particular turn.

## usage.output_tokens - It shows how much output tokens used on the particular turn.

## open prompt and tight prompt - Which is used to control the temparature of the reply more or less random.

## schema - It is guarantee the shape of the LLM output which matches with ours. It is useful instead writing a manual json shapes which causes shape mismatch. It is useful to avoid getting invalid JSON, missing fields, inconsistent types, or other schema violations, even with careful prompting.

## field_validator - You can validate a particular field using this inorder to check extra business rule to be more realistic validation failures to practise on.