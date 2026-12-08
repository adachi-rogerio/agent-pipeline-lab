"""Eval: does the LLM classifier label real-world phrasing correctly?"""
import os
import sys

from agent.llm import classify
from agent.router import route

THRESHOLD = 0.75

CASES = [
    ("Can you push the new build to production?", "deploy"),
    ("Roll out version 2.3 please", "deploy"),
    ("Is the bot alive right now?", "status"),
    ("The API keeps timing out, is something broken?", "status"),
    ("Where do I find the setup guide?", "help"),
    ("How do I add a new intent?", "help"),
    ("What's the weather in Lisbon?", "fallback"),
    ("Tell me a joke", "fallback"),
]


def main() -> int:
    rows, llm_hits, kw_hits = [], 0, 0
    for message, expected in CASES:
        got, kw = classify(message), route(message)
        llm_hits += got == expected
        kw_hits += kw == expected
        rows.append(f"| {message} | {expected} | {kw} | {got} {'✅' if got == expected else '❌'} |")

    score = llm_hits / len(CASES)
    report = "\n".join([
        f"### Intent eval: {llm_hits}/{len(CASES)} ({score:.0%}), threshold {THRESHOLD:.0%}",
        f"Keyword router on the same cases: {kw_hits}/{len(CASES)}",
        "",
        "| message | expected | keyword | llm |",
        "|---|---|---|---|",
        *rows,
    ])
    print(report)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a") as f:
            f.write(report + "\n")
    return 0 if score >= THRESHOLD else 1


if __name__ == "__main__":
    sys.exit(main())
