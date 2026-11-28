"""Regression tests for two problems found while writing the tests (both now fixed)."""
from pathlib import Path

import app as app_module


def test_debug_mode_is_not_switched_on():
    source = Path(app_module.__file__).read_text(encoding="utf-8")

    assert "debug=True" not in source


def test_json_null_body_is_a_client_error_not_a_crash():
    response = app_module.app.test_client().post("/ask", data="null", content_type="application/json")

    assert response.status_code == 400