"""Problems found while writing the tests. Marked xfail: they are expected to fail until fixed.

When a problem is fixed, pytest reports the test as XPASS: delete its xfail marker.
"""
from pathlib import Path

import pytest

import app as app_module


@pytest.mark.xfail(reason="Teacher feedback M3: turn debug mode off. app.py ends with app.run(debug=True).")
def test_debug_mode_is_not_switched_on():
    source = (Path(app_module.__file__)).read_text(encoding="utf-8")

    assert "debug=True" not in source


@pytest.mark.xfail(
    reason="Sending the JSON value null to /ask crashes with a 500. "
    "Fix: data = request.get_json(silent=True) or {} in ask()."
)
def test_json_null_body_is_a_client_error_not_a_crash():
    response = app_module.app.test_client().post("/ask", data="null", content_type="application/json")

    assert response.status_code == 400
