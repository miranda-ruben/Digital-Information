"""When nothing matches or the input is bad, the app must refuse cleanly and not call Gemini."""
import pytest

import app as app_module
from conftest import MATCHING_QUESTION


@pytest.mark.parametrize(
    "question",
    [
        "zzzz qqqq xyzzy",             # words that appear in no official source
        "what is the",                 # only filler words, nothing left to match
        "What is on the cafeteria menu?",   # off-topic for the Erasmus sources
    ],
)
def test_no_matching_source_gives_refusal_and_does_not_call_gemini(ask, question):
    response, fake = ask(question, gemini="Gemini must not be asked")

    assert response.status_code == 200
    assert response.get_json() == {"answer": app_module.VALID_REFUSAL}
    assert fake.models.calls == []  # no guess, no API call, no quota used


def test_refusal_names_where_to_go_next():
    # The teacher wants "contact <office>", not a bare "no".
    assert "contact" in app_module.VALID_REFUSAL.lower()


@pytest.mark.parametrize("question", ["", "   ", "\n\t "])
def test_empty_question_is_rejected_with_400(ask, question):
    response, fake = ask(question)

    assert response.status_code == 400
    assert "error" in response.get_json()
    assert fake.models.calls == []


def test_missing_question_field_is_rejected_with_400(monkeypatch):
    response = app_module.app.test_client().post("/ask", json={})

    assert response.status_code == 400
    assert "error" in response.get_json()


def test_request_that_is_not_json_does_not_crash_the_server():
    response = app_module.app.test_client().post("/ask", data="hello")

    assert response.status_code < 500  # a client error, never a server crash


def test_question_with_a_matching_source_does_reach_gemini(ask, approved_url):
    # Guards the tests above: if matching broke and nothing ever matched,
    # the refusal tests would pass for the wrong reason.
    response, fake = ask(MATCHING_QUESTION, gemini=f"606 EUR. {approved_url}")

    assert response.status_code == 200
    assert len(fake.models.calls) == 1


def test_home_page_is_served():
    response = app_module.app.test_client().get("/")

    assert response.status_code == 200
    assert b"<html" in response.data.lower()
