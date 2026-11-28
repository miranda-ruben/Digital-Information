"""When Gemini fails, the student gets a short clear message, never a crash or internal details."""
import pytest
from google.genai.errors import ClientError, ServerError

from conftest import MATCHING_QUESTION


def client_error(code):
    return ClientError(code, {"error": {"code": code, "message": "secret internal detail", "status": "X"}})


def server_error(code):
    return ServerError(code, {"error": {"code": code, "message": "secret internal detail", "status": "X"}})


def test_quota_exceeded_returns_429_with_a_clear_message(ask):
    response, _ = ask(MATCHING_QUESTION, gemini=client_error(429))

    assert response.status_code == 429
    assert "request limit" in response.get_json()["error"].lower()


def test_gemini_overloaded_returns_503_with_a_clear_message(ask):
    response, _ = ask(MATCHING_QUESTION, gemini=server_error(503))

    assert response.status_code == 503
    assert "temporarily unavailable" in response.get_json()["error"].lower()


@pytest.mark.parametrize("code", [400, 403, 404])
def test_other_client_errors_return_502(ask, code):
    response, _ = ask(MATCHING_QUESTION, gemini=client_error(code))

    assert response.status_code == 502
    assert "error" in response.get_json()


def test_unexpected_exception_returns_500_with_a_message(ask):
    response, _ = ask(MATCHING_QUESTION, gemini=RuntimeError("connection reset"))

    assert response.status_code == 500
    assert "error" in response.get_json()


@pytest.mark.parametrize(
    "failure",
    [client_error(429), client_error(400), server_error(503), RuntimeError("secret internal detail")],
)
def test_failures_never_show_an_answer_and_never_leak_internal_details(ask, failure):
    response, _ = ask(MATCHING_QUESTION, gemini=failure)

    body = response.get_json()
    assert "answer" not in body
    assert "secret internal detail" not in response.get_data(as_text=True)


def test_a_failure_does_not_break_the_next_question(ask, monkeypatch, approved_url):
    # The app keeps no broken state: after a failed call, a normal call works.
    ask(MATCHING_QUESTION, gemini=server_error(503))
    response, _ = ask(MATCHING_QUESTION, gemini=f"606 EUR. {approved_url}")

    assert response.status_code == 200
    assert "answer" in response.get_json()
