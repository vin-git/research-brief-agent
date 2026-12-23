"""
Week 1 - Day 3: run 20 topics, count failures, retry once with the error text.
Run:  uv run day3_reliability.py
Results are saved to results/day3_<timestamp>.jsonl so you can read them like traces.
Target: 20/20 valid InitialPlan objects.
"""
import json
import os
import sys
import time
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
from anthropic import Anthropic
from pydantic import BaseModel, ValidationError, field_validator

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

    # Extra business rule = more realistic validation failures to practise on.
    @field_validator("search_queries")
    @classmethod
    def three_to_five(cls, v: list[str]) -> list[str]:
        if not 3 <= len(v) <= 5:
            raise ValueError(f"need 3 to 5 search queries, got {len(v)}")
        if any(not q.strip() for q in v):
            raise ValueError("search queries must not be empty")
        return v


SYSTEM = (
    "You are a research planner. Reply with ONLY a JSON object, no other text, no code fences, "
    'in exactly this shape: {"summary": "<2 sentences>", "search_queries": ["<query>", ...]} '
    "with 3 to 5 search queries."
)

TOPICS = [
    "How AI agents use tools",
    "Drupal 11 new features",
    "Headless CMS vs traditional CMS",
    "Carbon footprint of large language models",
    "History of the Forest Stewardship Council",
    "Best practices for API rate limiting",
    "How vector databases work",
    "Mobile payments growth in India",
    "Prompt injection attacks on AI agents",
    "Music streaming royalties for independent artists",
    "Caching strategies for high-traffic websites",
    "Pros and cons of microservices",
    "How LangGraph checkpointing works",
    "Accessibility requirements for public websites (WCAG)",
    "Hotel booking platform pricing models",
    "Remote work productivity research",
    "Open source licensing basics",
    "How search engines rank pages",
    "Electric vehicle adoption in Europe",
    "Evaluating LLM output quality",
]


# Run with:  uv run day3_reliability.py            -> manual mode (prompt only)
#            uv run day3_reliability.py structured -> structured outputs mode
MODE = sys.argv[1] if len(sys.argv) > 1 else "manual"

# The schema the API must follow in structured mode (same shape as InitialPlan).
PLAN_SCHEMA = {
    "type": "object",
    "properties": {
        "summary": {"type": "string"},
        "search_queries": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["summary", "search_queries"],
    "additionalProperties": False,
}


def ask(messages: list[dict]) -> str:
    if MODE == "structured":
        # The API constrains the reply to PLAN_SCHEMA. We still get the raw JSON text
        # back and validate it ourselves below, so both modes are scored the same way.
        resp = client.messages.create(
            model=MODEL, max_tokens=1024, system=SYSTEM, messages=messages,
            output_config={"format": {"type": "json_schema", "schema": PLAN_SCHEMA}},
        )
    else:
        resp = client.messages.create(model=MODEL, max_tokens=1024, system=SYSTEM, messages=messages)
    return get_text(resp)


def get_plan(topic: str) -> tuple[InitialPlan | None, int, list[str]]:
    """Returns (plan or None, attempts used, list of error texts)."""
    messages = [{"role": "user", "content": f"Topic: {topic}"}]
    errors: list[str] = []
    for attempt in (1, 2):                       # first try + one retry
        text = ask(messages)
        try:
            return InitialPlan.model_validate_json(text), attempt, errors
        except ValidationError as e:
            errors.append(str(e))
            # The key move: show the model its own output and the exact error.
            messages += [
                {"role": "assistant", "content": text},
                {"role": "user", "content": f"Your reply failed validation:\n{e}\n"
                                            "Return ONLY the corrected JSON object."},
            ]
    return None, 2, errors


def main() -> None:
    Path("results").mkdir(exist_ok=True)
    out_path = Path("results") / f"day3_{MODE}_{datetime.now():%Y%m%d_%H%M%S}.jsonl"
    first_try = retried_ok = failed = 0

    with out_path.open("w") as f:
        for i, topic in enumerate(TOPICS, start=1):
            start = time.time()
            plan, attempts, errors = get_plan(topic)
            secs = time.time() - start

            if plan and attempts == 1:
                first_try += 1; status = "OK"
            elif plan:
                retried_ok += 1; status = "OK after retry"
            else:
                failed += 1; status = "FAILED"

            print(f"{i:2}. [{status:15}] {topic}  ({secs:.1f}s)")
            f.write(json.dumps({
                "topic": topic, "status": status, "attempts": attempts, "seconds": round(secs, 2),
                "errors": errors, "plan": plan.model_dump() if plan else None,
            }) + "\n")

    total = len(TOPICS)
    print(f"\nMode: {MODE}")
    print(f"First try: {first_try}/{total} | after retry: {retried_ok} | failed: {failed}")
    print(f"Valid overall: {first_try + retried_ok}/{total}  -> results in {out_path}")


if __name__ == "__main__":
    main()
