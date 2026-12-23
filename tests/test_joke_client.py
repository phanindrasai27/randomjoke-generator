import pytest
from pathlib import Path
import requests
from streamlit.testing.v1 import AppTest

import joke_client
from joke_client import JOKE_API_URL, fetch_joke

# An absolute path: streamlit resolves a relative one against this file, not the cwd.
APP = str(Path(__file__).resolve().parent.parent / "app.py")

GOOD_JOKE = {"type": "programming",
             "setup": "Why do programmers prefer dark mode?",
             "punchline": "Because light attracts bugs."}


class FakeResponse:
    def __init__(self, payload, status_error=None):
        self._payload = payload
        self._status_error = status_error

    def raise_for_status(self):
        if self._status_error is not None:
            raise self._status_error

    def json(self):
        return self._payload


class FakeSession:
    def __init__(self, response):
        self.response = response
        self.calls = []

    def get(self, url, timeout=None):
        self.calls.append((url, timeout))
        return self.response


def test_fetch_joke_returns_the_three_displayed_fields():
    session = FakeSession(FakeResponse(GOOD_JOKE))
    assert fetch_joke(session=session) == GOOD_JOKE


def test_fetch_joke_uses_the_public_api_by_default():
    session = FakeSession(FakeResponse(GOOD_JOKE))
    fetch_joke(session=session)
    assert session.calls[0][0] == JOKE_API_URL
    assert session.calls[0][1] is not None


def test_fetch_joke_rejects_a_response_missing_fields():
    session = FakeSession(FakeResponse({"type": "programming", "setup": "..."}))
    with pytest.raises(ValueError) as error:
        fetch_joke(session=session)
    assert "punchline" in str(error.value)


def test_fetch_joke_raises_on_an_http_error():
    session = FakeSession(FakeResponse({}, status_error=requests.exceptions.HTTPError("500")))
    with pytest.raises(requests.exceptions.HTTPError):
        fetch_joke(session=session)


def test_fetch_joke_rejects_a_list_of_jokes():
    session = FakeSession(FakeResponse([GOOD_JOKE, GOOD_JOKE]))
    with pytest.raises(ValueError) as error:
        fetch_joke(session=session)
    assert "single joke object" in str(error.value)


def test_fetch_joke_rejects_a_field_that_is_not_text():
    session = FakeSession(FakeResponse({"type": "programming", "setup": ["a", "list"],
                                        "punchline": "Because light attracts bugs."}))
    with pytest.raises(ValueError) as error:
        fetch_joke(session=session)
    assert "setup" in str(error.value)


def test_page_fetches_exactly_once_per_run(monkeypatch):
    calls = []

    def fake_fetch():
        calls.append(1)
        return {"type": "programming", "setup": "Why dark mode?", "punchline": "Bugs."}

    monkeypatch.setattr(joke_client, "fetch_joke", fake_fetch)
    app = AppTest.from_file(APP).run()
    assert not app.exception
    assert len(calls) == 1
    app.button[0].click().run()
    assert len(calls) == 2
    assert any("Why dark mode?" in heading.value for heading in app.subheader)


def test_page_shows_an_error_and_keeps_the_button(monkeypatch):
    def failing_fetch():
        raise ValueError("joke response is missing: punchline")

    monkeypatch.setattr(joke_client, "fetch_joke", failing_fetch)
    app = AppTest.from_file(APP).run()
    assert len(app.error) == 1
    assert "Could not load a joke" in app.error[0].value
    assert len(app.button) == 1
