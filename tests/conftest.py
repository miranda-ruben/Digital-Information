"""Shared setup for the tests.

The tests NEVER call the real Gemini API. A fake client is plugged into app.py,
so they run offline, cost nothing and need no real API key.
"""
import os
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

# app.py stops at import time if there is no key, so set a fake one first.
# (load_dotenv() does not override a variable that is already set.)
os.environ["GEMINI_API_KEY"] = "test-key-not-real"

import app as app_module  # noqa: E402


class FakeResponse:
    def __init__(self, text):
        self.text = text


class FakeModels:
    """Stands in for client.models. `outcome` is the text to return, or an exception to raise."""

    def __init__(self, outcome):
        self.outcome = outcome
        self.calls = []

    def generate_content(self, model, contents):
        self.calls.append({"model": model, "contents": contents})
        if isinstance(self.outcome, BaseException):
            raise self.outcome
        return FakeResponse(self.outcome)


class FakeClient:
    def __init__(self, outcome):
        self.models = FakeModels(outcome)


@pytest.fixture
def approved_url():
    """Any URL that is on the approved list."""
    return app_module.APPROVED_SOURCES[0]


@pytest.fixture
def ask(monkeypatch):
    """Send a question to /ask with a fake Gemini.

    Usage:  response, fake = ask("question", gemini="what Gemini returns or an exception")
    `fake.models.calls` lists every call that reached Gemini.
    """

    def _ask(question, gemini="unused"):
        fake = FakeClient(gemini)
        monkeypatch.setattr(app_module, "client", fake)
        response = app_module.app.test_client().post("/ask", json={"question": question})
        return response, fake

    return _ask


# A question the real sources can answer, so the app does call Gemini.
MATCHING_QUESTION = "How much is the Erasmus+ monthly grant for Germany?"
