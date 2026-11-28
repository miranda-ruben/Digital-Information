"""Score answers against the expected key points (M4 evaluation)."""

import json
import os
import sys
import time
from pathlib import Path

from dotenv import load_dotenv

REFUSAL_START = "I couldn't find this in the official information"
NOT_VERIFIED_START = "I couldn't verify this answer"


def build_judge_prompt(answer, key_points):
    numbered = "\n".join(f"{i}. {point}" for i, point in enumerate(key_points, start=1))
    return (
        "You are grading an answer from a university assistant.\n"
        "For each numbered key point, decide whether the ANSWER clearly contains that "
        "information (same meaning is enough; exact wording is not needed). "
        "If the answer is vague, contradicts the point, or does not mention it, the "
        "result is false.\n\n"
        f"KEY POINTS:\n{numbered}\n\n"
        f"ANSWER:\n{answer}\n\n"
        'Reply with JSON only, in this form: {"results": [true, false, ...]} '
        f"with exactly {len(key_points)} booleans, in the same order as the key points."
    )


def parse_judge_reply(text, expected_count):
    """Return a list of booleans, or None if the reply is unusable."""
    try:
        results = json.loads(text)["results"]
    except (ValueError, KeyError, TypeError):
        return None
    if not isinstance(results, list) or len(results) != expected_count:
        return None
    if not all(isinstance(r, bool) for r in results):
        return None
    return results


def is_non_answer(answer):
    answer = (answer or "").strip()
    return (
        not answer
        or answer.startswith("ERROR:")
        or answer.startswith(REFUSAL_START)
        or answer.startswith(NOT_VERIFIED_START)
    )


def judge(client, model, answer, key_points, attempts=3):
    prompt = build_judge_prompt(answer, key_points)
    for attempt in range(attempts):
        try:
            response = client.models.generate_content(
                model=model,
                contents=prompt,
                config={"response_mime_type": "application/json", "temperature": 0},
            )
            parsed = parse_judge_reply(response.text or "", len(key_points))
            if parsed is not None:
                return parsed
        except Exception as error:  # 429 / 503 etc.: wait and retry
            print(f"  judge call failed ({error}); retrying...")
        time.sleep(5 * (attempt + 1))
    return None


def score_file(client, model, path):
    cases = json.loads(Path(path).read_text(encoding="utf-8"))
    scored = []
    for i, case in enumerate(cases, start=1):
        points = case["expected_key_points"]
        answer = case.get("answer", "")
        print(f"Scoring {i}/{len(cases)}...")
        if is_non_answer(answer):
            hits = [False] * len(points)
            note = "refusal/error - scored 0"
        else:
            hits = judge(client, model, answer, points)
            note = ""
            if hits is None:
                hits = [False] * len(points)
                note = "judge failed - scored 0, re-run"
        scored.append({
            "question": case["question"],
            "covered": sum(hits),
            "total": len(points),
            "score": round(sum(hits) / len(points), 3),
            "points": [{"key_point": p, "found": h} for p, h in zip(points, hits)],
            "note": note,
        })
    return scored


def summarise(scored):
    covered = sum(s["covered"] for s in scored)
    total = sum(s["total"] for s in scored)
    average = sum(s["score"] for s in scored) / len(scored)
    return {
        "questions": len(scored),
        "key_points_covered": covered,
        "key_points_total": total,
        "overall_percent": round(100 * covered / total, 1),
        "average_per_question_percent": round(100 * average, 1),
        "questions_with_zero": sum(1 for s in scored if s["covered"] == 0),
    }


def main(paths):
    from google import genai

    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise SystemExit("GEMINI_API_KEY was not found in the .env file.")
    client = genai.Client(api_key=api_key)
    model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

    summaries = {}
    for path in paths:
        scored = score_file(client, model, path)
        summary = summarise(scored)
        summaries[path] = summary
        out = Path(path).with_name(Path(path).stem + "_scores.json")
        out.write_text(
            json.dumps({"summary": summary, "questions": scored}, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
        print(f"\n{path}: {summary['key_points_covered']}/{summary['key_points_total']} "
              f"key points = {summary['overall_percent']}%  (details in {out.name})\n")

    if len(paths) == 2:
        a, b = (summaries[p] for p in paths)
        print(f"BEFORE {a['overall_percent']}%  ->  AFTER {b['overall_percent']}%  "
              f"({b['overall_percent'] - a['overall_percent']:+.1f} points)")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    main(sys.argv[1:3])

"""Usage (from the project folder):
    python score_key_points.py evaluation_before.json     # score the "before" answers
    python score_key_points.py experiment_results.json    # score the "after" answers
    python score_key_points.py before.json after.json      # compare two runs

Each input file is a list of {"question", "expected_key_points", "answer", ...}
(the format experiment.py writes). Gemini acts as a judge and answers, for every
key point, whether the answer contains it. The script then counts the results.
A refusal or an ERROR answer scores 0 without calling Gemini.
"""