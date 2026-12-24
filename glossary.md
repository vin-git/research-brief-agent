## LLM - 
Large Language Model, is the brain of the Agent which is the main reasoning engine behind the agent.

## Agent - 
Agent is an application which performs an action on its own repeatedly with the help of LLM, tools use, memory etc., until the goal is achieved.

## Token - 
Every input messages to LLM or output messages from LLM are converted into tokens. LLM consumes input token and predict the next token.

## System Prompt - 
It is a rule that agent should follow every single time. it's sent separately from the messages and sets the role, rules and format for the whole conversation. it's an instruction the model should follow, not a guarantee.

## Context window - 
The context window is the maximum number of tokens the model can handle in one call, like a size limit. What fills it on each call is the system prompt, the messages, the tool definitions and the reply.

## trace - 
a record of every step of a run (what was called, the inputs, the result, errors, time and tokens), so you can see what happened afterwards. the .jsonl file in the results folder created on Day 3 which shows the trace of input request, error and output messages of each call to the LLM.

## messages - 
It is basically contains an input prompt given by the user and also the output messages from the assistant. So it contains the history of conversation since the API is stateless we need to send every messages of the conversation every single time.

## prompt - 
A prompt is any instruction text sent to the model, including the system prompt. The user message is only one kind.

## max_tokens - 
It is a maximum output token allowed to send from the LLM. reasoning/thinking tokens count toward it as well. That's the reason the replies were getting cut off.

## stop_reason - 
It is a metadata which tells the turn has to be continue or end_turn (finished) also it show the status of max_tokens (cut off) if the token exceeded, tool_use (wants a tool), which means "I want to call a tool".

## usage.input_tokens - 
It shows how much input tokens consumed on the particular turn. grows with every turn, because the whole history is sent again each time. This is the reason agents get expensive.

## usage.output_tokens - 
It shows how much output tokens used on the particular turn.

## open prompt and tight prompt - 
A tight prompt controls consistency and format through clear instructions, not through randomness.

## schema - 
It guarantees the shape of the LLM output which matches with ours. It is useful instead writing a manual json shapes which causes shape mismatch. It is useful to avoid getting invalid JSON, missing fields, inconsistent types, or other schema violations, even with careful prompting. it's structured outputs that enforces it and it guarantees the shape, not our business rules.

## field_validator - 
a custom rule on one field, beyond its type, which runs in your code after parsing and raises a validation error when it fails. You can validate a particular field using this in order to check extra business rule.

## Tool/function calling - 
If model wants to perform some action, it sends the tool_use, as a signal in the stop_reason and the code does is the one who runs it.

## Agent loop - 
It is loop which performs actions towards to complete until a final goal reached. the cycle of call model → run tool → append result → repeat, and what makes it stop.

## Workflow vs agent - 
In Workflow the code itself decide what could be the next step but in agent the next step is decided by the LLM. 

## Eval - 
It is the evaluation or testing the final output of the agent before moving to production with golden test set and other eval tests. Basically how you measure whether the agent works. evals keep running after you launch, too and they also check the steps the agent took, not just the final output.

## RAG and embedding - 
RAG is useful when your model needs the extra information which is specific to your goal but the model doesn't know. find the relevant text and insert it into the prompt before the model answers. Embedding is after making chunks from your document convert this into a vectors which is helpful to find text that is similar in meaning.

## Checkpoint - 
Saved progress so a crashed run can resume.

## Human-in-the-loop - 
the agent pauses and waits for a person's approval before continuing. This is very helpful before the agent perform any critical actions like payments, refund etc.

## Sub-agent - 
It is helpful when you need to perform specific sub tasks with isolated context on its own without using the main context.

## Prompt caching - 
It is necessary to reduce the token cost to reusing an unchanged prompt prefix so you don't pay full price to process it again each call.

