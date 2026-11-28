"""Offline tests for the key-point scoring script (no Gemini calls)."""
import json

import score_key_points as sk


class FakeResponse:
    def __init__(self, text):
        self.text = text


class FakeModels:
    def __init__(self, texts):
        self.texts = list(texts)
        self.calls = 0

    def generate_content(self, **kwargs):
        self.calls += 1
        return FakeResponse(self.texts.pop(0))


class FakeClient:
    def __init__(self, texts):
        self.models = FakeModels(texts)


def test_parse_accepts_correct_reply():
    assert sk.parse_judge_reply('{"results": [true, false]}', 2) == [True, False]


def test_parse_rejects_wrong_length_or_garbage():
    assert sk.parse_judge_reply('{"results": [true]}', 2) is None
    assert sk.parse_judge_reply("not json", 2) is None
    assert sk.parse_judge_reply('{"results": ["yes", "no"]}', 2) is None


def test_refusal_and_error_score_zero_without_calling_gemini(tmp_path):
    cases = [
        {"question": "q1", "expected_key_points": ["a", "b"], "answer": sk.REFUSAL_START + " ..."},
        {"question": "q2", "expected_key_points": ["a"], "answer": "ERROR: boom"},
    ]
    path = tmp_path / "r.json"
    path.write_text(json.dumps(cases), encoding="utf-8")
    client = FakeClient([])

    scored = sk.score_file(client, "m", path)

    assert [s["covered"] for s in scored] == [0, 0]
    assert client.models.calls == 0


def test_scores_and_summary_are_counted_correctly(tmp_path):
    cases = [
        {"question": "q1", "expected_key_points": ["a", "b", "c", "d"], "answer": "text"},
        {"question": "q2", "expected_key_points": ["a", "b"], "answer": "text"},
    ]
    path = tmp_path / "r.json"
    path.write_text(json.dumps(cases), encoding="utf-8")
    client = FakeClient(['{"results": [true, true, true, false]}', '{"results": [true, false]}'])

    scored = sk.score_file(client, "m", path)
    summary = sk.summarise(scored)

    assert [s["covered"] for s in scored] == [3, 1]
    assert summary["key_points_covered"] == 4
    assert summary["key_points_total"] == 6
    assert summary["overall_percent"] == 66.7