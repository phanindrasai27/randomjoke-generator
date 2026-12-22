import pytest
import requests

from joke_client import JOKE_API_URL, fetch_joke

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
