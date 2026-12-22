"""Fetch a random joke from the public joke API.

Kept separate from the Streamlit interface so it can be tested without a
network call or a running app.
"""

import requests

JOKE_API_URL = "https://official-joke-api.appspot.com/random_joke"
REQUIRED_FIELDS = ("type", "setup", "punchline")
DEFAULT_TIMEOUT = 15


def fetch_joke(url=JOKE_API_URL, session=None, timeout=DEFAULT_TIMEOUT):
    """Return one joke as a dict with type, setup and punchline.

    Raises requests exceptions when the API cannot be reached, and ValueError
    when the response is not one joke object with the fields the app displays,
    or when a field is not non-empty text.
    """
    session = session or requests
    response = session.get(url, timeout=timeout)
    response.raise_for_status()
    joke = response.json()
    if not isinstance(joke, dict):
        raise ValueError("joke response is not a single joke object")
    missing = [field for field in REQUIRED_FIELDS if field not in joke]
    if missing:
        raise ValueError("joke response is missing: " + ", ".join(missing))
    not_text = [field for field in REQUIRED_FIELDS
                if not isinstance(joke[field], str) or not joke[field].strip()]
    if not_text:
        raise ValueError("joke fields are not non-empty text: " + ", ".join(not_text))
    return {field: joke[field] for field in REQUIRED_FIELDS}
