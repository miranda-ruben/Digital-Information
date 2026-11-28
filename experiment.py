import json
import time
from app import app, VALID_REFUSAL

with open("expected_answers.json", "r", encoding="utf-8") as file:
    test_cases = json.load(file)["questions"]

results = []
test_client = app.test_client()

for i, case in enumerate(test_cases, start=1):
    question = case["question"]
    expected_key_points = case["expected_key_points"]

    print(f"Running question {i}/{len(test_cases)}...")
    started_at = time.perf_counter()

    sources = []
    status_code = None

    try:
        response = test_client.post(
            "/ask",
            json={"question": question}
        )

        data = response.get_json() or {}
        status_code = response.status_code

        if status_code == 200:
            answer = data.get("answer", "")
            sources = data.get("sources", [])
        else:
            answer = f"ERROR: {data.get('error', 'Unknown error')}"

    except Exception as error:
        answer = f"ERROR: {error}"

    latency_ms = round(
        (time.perf_counter() - started_at) * 1000, 2
    )

    results.append({
        "question": question,
        "expected_key_points": expected_key_points,
        "answer": answer,
        "sources": sources,
        "status_code": status_code,
        "latency_ms": latency_ms
    })

    print(answer)
    print(f"Latency: {latency_ms} ms")
    print("-" * 40)

    if i < len(test_cases):
        time.sleep(5)

with open("experiment_results.json", "w", encoding="utf-8") as file:
    json.dump(results, file, indent=2, ensure_ascii=False)

print("Finished! Results saved to experiment_results.json")