"""The answer check: only answers that cite approved uni.lu pages may reach the student."""
import pytest

import app as app_module
from conftest import MATCHING_QUESTION

UNVERIFIED = "I couldn't verify this answer using the approved university sources."
FAKE_URL = "https://www.example.com/not-an-official-page"


# ---- check_source() on its own -------------------------------------------------

def test_answer_citing_an_approved_url_passes(approved_url):
    assert app_module.check_source(f"The grant is 606 EUR. {approved_url} Last checked: 12.11.2026")


def test_answer_citing_an_unapproved_url_is_rejected():
    assert not app_module.check_source(f"See {FAKE_URL}")


def test_one_bad_link_among_good_ones_rejects_the_whole_answer(approved_url):
    assert not app_module.check_source(f"Good: {approved_url} Bad: {FAKE_URL}")


def test_answer_without_any_link_is_rejected():
    assert not app_module.check_source("The grant is 606 EUR per month.")


def test_modified_approved_url_is_rejected(approved_url):
    # "Never invent or modify URLs": a longer path or http instead of https is not the approved page.
    assert not app_module.check_source(approved_url + "extra")
    assert not app_module.check_source(approved_url.replace("https://", "http://", 1))


@pytest.mark.parametrize("suffix", [".", ",", ")", ".)", ";", "!"])
def test_punctuation_after_an_approved_url_is_ignored(approved_url, suffix):
    assert app_module.check_source(f"(see {approved_url}{suffix}")


def test_the_standard_refusal_passes_even_though_it_has_no_link():
    assert app_module.check_source(app_module.VALID_REFUSAL)
    assert app_module.check_source("  " + app_module.VALID_REFUSAL.replace(" ", "  ") + "\n")


@pytest.mark.parametrize("answer", ["", "   ", None, 42, ["list"]])
def test_empty_or_non_text_answers_are_rejected(answer):
    assert not app_module.check_source(answer)


# ---- get_source_dates() ----------------------------------------------------------

def test_source_list_has_each_cited_page_once_with_its_last_checked_date(approved_url):
    answer = f"Step one {approved_url}. Step two {approved_url}."

    assert app_module.get_source_dates(answer) == [
        {"url": approved_url, "last_checked": app_module.SOURCE_CHECK_DATES[approved_url]}
    ]


def test_source_list_leaves_out_links_that_are_not_official():
    assert app_module.get_source_dates(f"See {FAKE_URL}") == []


# ---- through the real /ask route ---------------------------------------------------

def test_answer_with_unapproved_link_is_replaced_by_the_could_not_verify_message(ask):
    response, fake = ask(MATCHING_QUESTION, gemini=f"It is 606 EUR. Source: {FAKE_URL}")

    assert response.status_code == 200
    assert response.get_json() == {"answer": UNVERIFIED}  # the bad text never reaches the student
    assert len(fake.models.calls) == 1


def test_answer_without_a_link_is_replaced_by_the_could_not_verify_message(ask):
    response, _ = ask(MATCHING_QUESTION, gemini="It is 606 EUR per month.")

    assert response.get_json() == {"answer": UNVERIFIED}


@pytest.mark.parametrize("gemini_text", ["", None, "   "])
def test_empty_gemini_answer_is_replaced_by_the_could_not_verify_message(ask, gemini_text):
    response, _ = ask(MATCHING_QUESTION, gemini=gemini_text)

    assert response.status_code == 200
    assert response.get_json() == {"answer": UNVERIFIED}


def test_valid_answer_is_returned_with_its_official_sources(ask, approved_url):
    answer = f"The grant for Germany is 606 EUR per month. {approved_url} Last checked: 12.11.2026"
    response, _ = ask(MATCHING_QUESTION, gemini=answer)

    body = response.get_json()
    assert response.status_code == 200
    assert body["answer"] == answer
    assert body["sources"] == [
        {"url": approved_url, "last_checked": app_module.SOURCE_CHECK_DATES[approved_url]}
    ]


def test_gemini_refusal_is_passed_through_with_no_sources(ask):
    response, _ = ask(MATCHING_QUESTION, gemini=app_module.VALID_REFUSAL)

    assert response.get_json() == {"answer": app_module.VALID_REFUSAL, "sources": []}
