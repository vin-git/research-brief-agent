"""
Week 1 - Day 1: your first LLM API call.
Run:  uv run day1_first_call.py
Needs ANTHROPIC_API_KEY in your .env file.
"""
import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()                                  # reads .env into environment variables
client = Anthropic()                           # picks up ANTHROPIC_API_KEY automatically
MODEL = os.getenv("MODEL", "claude-haiku-5-5") # cheap + fast for learning; change in .env


def get_text(response) -> str:
    """Join only the text blocks. The reply can also hold other block types
    (e.g. a 'thinking' block with the model's reasoning) before the text."""
    return "".join(block.text for block in response.content if block.type == "text")


# --- Part 1: the simplest call -------------------------------------------
system_prompt = "You are a concise research assistant. Answer in 2 sentences."
messages = []
messages.append({"role": "user", "content": "Give me one research question about Drupal and AI."})

response = client.messages.create(
    model=MODEL,
    max_tokens=300,                            # hard cap on the reply length
    system=system_prompt,  # the rules
    messages=messages,
)

print("=== Reply1 ===")
#print(get_text(response))                # the reply is a list of content blocks
reply_1 = get_text(response)                # the reply is a list of content blocks
print(reply_1)
print("\n=== Metadata ===")
print("stop_reason :", response.stop_reason)   # 'end_turn' = finished normally, 'max_tokens' = cut off
print("input tokens:", response.usage.input_tokens)
print("output tokens:", response.usage.output_tokens)
messages.append({"role": "assistant", "content": reply_1})
# --- Part 2: a conversation = a list of messages you send every time -------
# The API has no memory. "Memory" is you re-sending the earlier turns.

messages.append({"role": "user", "content": "Now give me a brief answer of that question in couple of sentences."})

response_2 = client.messages.create(
    model=MODEL,
    max_tokens=300,
    system=system_prompt,
    messages=messages,
)
print("=== Reply2 ===")
reply_2 = get_text(response_2)
print(reply_2)
print("stop_reason :", response.stop_reason)   # 'end_turn' = finished normally, 'max_tokens' = cut off
print("input tokens:", response.usage.input_tokens)
print("output tokens:", response.usage.output_tokens)

messages.append({"role": "assistant", "content": reply_2})
messages.append({"role": "user", "content": "Is this topic related to backend or frontend?"})
response_3 = client.messages.create(
    model=MODEL,
    max_tokens=300,
    system=system_prompt,
    messages=messages
)

print("=== Reply3 ===")
reply_3 = get_text(response_3)
print(reply_3)
print("stop_reason :", response.stop_reason)   # 'end_turn' = finished normally, 'max_tokens' = cut off
print("input tokens:", response.usage.input_tokens)
print("output tokens:", response.usage.output_tokens)
#followup = client.messages.create(model=MODEL, max_tokens=300, messages=history)
#print("\n=== Follow-up using history ===")
#print(get_text(followup))
"""
# --- Part 3: run the same prompt twice --------------------------------------
# Older APIs had a `temperature` knob to make replies more or less random.
# Current Claude models and the current Python SDK no longer accept it.
# So you steer variety and consistency with the PROMPT (and, from Day 2, a schema).

for label, prompt in [
    ("open prompt", "Name a creative title for a blog post about AI agents."),
    ("tight prompt", "Give exactly one blog post title about AI agents, under 8 words, "
                     "no quotes, no explanation."),
]:
    for run in (1, 2):
        r = client.messages.create(
            model=MODEL, max_tokens=300,
            messages=[{"role": "user", "content": prompt}],
        )
        print(f"\n{label}, run {run}: {get_text(r)}")
"""