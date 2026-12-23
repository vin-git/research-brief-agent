"""
Week 1 - Day 2: make the model fill a Pydantic schema.
Run:  uv run day2_schema.py "your topic here"
Two ways, so you see the difference:
  A) Manual: ask for JSON in the prompt, validate it yourself (can fail - that's the lesson).
  B) Structured outputs: the API is constrained to the schema (the production way).
"""
import os
import sys
from dotenv import load_dotenv
from anthropic import Anthropic
from pydantic import BaseModel, ValidationError

load_dotenv()
client = Anthropic()
MODEL = os.getenv("MODEL", "claude-haiku-5-5")


def get_text(response) -> str:
    """Join only the text blocks. The reply can also hold other block types
    (e.g. a 'thinking' block with the model's reasoning) before the text."""
    return "".join(block.text for block in response.content if block.type == "text")



class InitialPlan(BaseModel):
    summary: str
    search_queries: list[str]
    audience: str

topic = sys.argv[1] if len(sys.argv) > 1 else "How Drupal sites can use AI agents"

# --- A) Manual JSON ---------------------------------------------------------
SYSTEM = (
    "You are a research planner. Reply with ONLY a JSON object, "
    'in exactly this shape: {"summary": "<2 sentences>", "search_queries": ["<query>", ...], "audience": "<1 word>",} '
    "with 3 to 5 search queries you would need to write a full report."
)
resp = client.messages.create(
    model=MODEL,
    max_tokens=1024,
    system=SYSTEM,
    messages=[{"role": "user", "content": f"Topic: {topic}"}],
)
raw_text = get_text(resp)
print("=== A) Raw model text ===")
print(raw_text)

try:
    plan = InitialPlan.model_validate_json(raw_text)
    print("\nValid! summary:", plan.summary)
    for q in plan.search_queries:
        print("  -", q)
except ValidationError as e:
    # Common causes: ```json fences around the JSON, extra words before it, a missing field.
    print("\nValidation FAILED:")
    print(e)

# --- B) Structured outputs --------------------------------------------------
result = client.messages.parse(
    model=MODEL,
    max_tokens=1024,
    messages=[{"role": "user", "content": f"Plan research on this topic with 3-5 search queries: {topic}"}],
    output_format=InitialPlan,
)
plan_b: InitialPlan = result.parsed_output
print("\n=== B) Structured output (already a Pydantic object) ===")
print(plan_b.model_dump_json(indent=2))
