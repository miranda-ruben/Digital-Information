
import json
import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai.errors import ServerError, ClientError

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)
model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")


def generate_with_retry(question, attempts=3):
    for attempt in range(attempts):
        try:
            return client.models.generate_content(
                model=model,
                contents=question
            )

        except ServerError as e:
            if e.code != 503 or attempt == attempts - 1:
                raise

            time.sleep(5 * (attempt + 1))


with open("expected_answers.json", encoding="utf-8") as file:
    test_cases = json.load(file)["questions"]

results = []

for i, case in enumerate(test_cases, start=1):

    question = case["question"]
    expected_key_points = case["expected_key_points"]

    print(f"Testing question {i}/{len(test_cases)}")

    started_at = time.perf_counter()

    try:
        response = generate_with_retry(question)
        answer = response.text or ""
        status_code = 200

    except (ClientError, ServerError) as error:
        answer = f"ERROR: {error}"
        status_code = error.code

    except Exception as error:
        answer = f"ERROR: {error}"
        status_code = 500

    latency_ms = round(
        (time.perf_counter() - started_at) * 1000, 2
    )

    results.append({
        "question": question,
        "expected_key_points": expected_key_points,
        "answer": answer,
        "sources": [],
        "status_code": status_code,
        "latency_ms": latency_ms
    })

    print(f"Status: {status_code}")
    print(f"Latency: {latency_ms} ms")

    if i < len(test_cases):
        time.sleep(5)


with open("baseline_results.json", "w", encoding="utf-8") as file:
    json.dump(results, file, indent=2, ensure_ascii=False)

print("Baseline experiment completed.")
