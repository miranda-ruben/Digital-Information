"""The official source library and the step that picks the right pages for a question."""
import datetime
from pathlib import Path

import pytest

import app as app_module

SOURCE_DIR = Path(app_module.SOURCE_DIR)
MD_FILES = sorted(SOURCE_DIR.glob("*.md"))


# ---- the library itself --------------------------------------------------------

def test_there_are_source_files():
    assert MD_FILES, "university_sources/ has no .md files"


def test_every_source_file_is_loaded_none_is_silently_skipped():
    loaded = {doc["filename"] for doc in app_module.SOURCES}

    assert loaded == {path.name for path in MD_FILES}


@pytest.mark.parametrize("path", MD_FILES, ids=lambda p: p.name)
def test_each_source_has_an_https_link_and_a_real_past_date(path):
    meta = app_module.read_header(path.read_text(encoding="utf-8"))

    assert meta.get("url", "").startswith("https://"), f"{path.name}: url missing or not https"
    last_checked = datetime.date.fromisoformat(meta.get("last_checked", ""))  # raises if not YYYY-MM-DD
    assert last_checked <= datetime.date.today(), f"{path.name}: last_checked is in the future"


def test_no_two_sources_share_a_link():
    urls = [doc["url"] for doc in app_module.SOURCES]

    assert len(urls) == len(set(urls))


def test_the_approved_list_matches_the_loaded_sources():
    assert app_module.APPROVED_SOURCES == [doc["url"] for doc in app_module.SOURCES]
    assert set(app_module.SOURCE_CHECK_DATES) == set(app_module.APPROVED_SOURCES)


def test_dates_are_shown_to_students_as_dd_mm_yyyy():
    assert app_module.to_dmy("2026-11-12") == "12.11.2026"


def test_header_reader_handles_files_without_a_header():
    assert app_module.read_header("no header here") == {}
    assert app_module.read_header("---\nurl: https://a.b/c\nlast_checked: 2026-01-02\n---\nbody") == {
        "url": "https://a.b/c",
        "last_checked": "2026-01-02",
    }


# ---- choosing the sources for a question --------------------------------------------

def test_at_most_six_sources_are_selected():
    assert len(app_module.select_sources("Erasmus semester abroad learning agreement grant")) <= 6


def test_nothing_is_selected_for_gibberish():
    assert app_module.select_sources("zzzz qqqq xyzzy") == []


@pytest.mark.parametrize(
    "question, expected_file",
    [
        ("How much is the Erasmus+ monthly grant for Germany?", "erasmus-Financial_support.md"),
        ("What are the steps as a free mover?", "free-mover.md"),
        ("Can I be exempted from the semester abroad?", "mobility-exemption.md"),
        ("In which semester can a Business Administration student go abroad?", "Departure-semester-mobility.md"),
        ("Where do I create my online learning agreement and how do I log in?", "FDEF-Online-agreement.md"),
        ("What do I send after returning?", "erasmus-after-exchange.md"),
    ],
)
def test_the_right_official_page_is_among_the_selected_sources(question, expected_file):
    selected = [doc["filename"] for doc in app_module.select_sources(question)]

    assert expected_file in selected


@pytest.mark.parametrize(
    "word_a, word_b",
    [("apply", "application"), ("exempted", "exemption"), ("nomination", "allocation")],
)
def test_different_wordings_of_the_same_idea_match(word_a, word_b):
    assert app_module.stem(word_a) == app_module.stem(word_b)
