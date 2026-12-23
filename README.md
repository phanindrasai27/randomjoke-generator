# randomjoke-generator

A single-page Streamlit app that shows one random joke from the public
[official-joke-api](https://official-joke-api.appspot.com/), with a button for
another. It is a small demo of calling an HTTP API from a Streamlit page.

## Requirements

- Python 3.11, the version the app and its tests were run on, because streamlit 1.68 needs 3.11 or newer
- A network connection, because the joke comes from a public API

## Setup

```bash
pip install -r requirements.txt
streamlit run app.py
```

Streamlit prints a local address (by default http://localhost:8501). Open it
and the page loads a joke.

## Hosted demo

The app was deployed on Streamlit Community Cloud some time ago:
https://randomjoke-generator-wey2rxappppotdfvcf8tntzp.streamlit.app/

That deployment is historical and unverified: when checked signed out it
redirected into a sign-in loop rather than showing the app. Treat the link as a
record of where it used to run, not as a working demo. The local setup above is
the way to run it.

## How it works

`app.py` is the page. `joke_client.py` calls
`https://official-joke-api.appspot.com/random_joke` and returns a single joke
object. It rejects a response that is not an object, that is missing `type`,
`setup` or `punchline`, or whose fields are not non-empty text. A failed call or
a rejected response shows an error on the page instead of a traceback, and the
**Another joke** button stays available so a retry needs no reload.

The page fetches once per run. A click on **Another joke** reruns the page,
which fetches exactly one new joke.

## Tests

```bash
pip install -r requirements.txt -r requirements-dev.txt
python -m pytest -q
```

The tests use a fake session, so they do not need the network. CI runs the same
command on Python 3.11 for pushes to `main` and for pull requests.

## Layout

- `app.py` - the Streamlit page
- `joke_client.py` - the API call and response check
- `tests/` - tests for the API call

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).
