# randomjoke-generator

A single-page Streamlit app that shows one random joke from the public
[official-joke-api](https://official-joke-api.appspot.com/), with a button for
another. It is a small demo of calling an HTTP API from a Streamlit page.

## Requirements

- Python 3.10 or newer
- A network connection, because the joke comes from a public API

## Setup

```bash
pip install -r requirements.txt
streamlit run app.py
```

Streamlit prints a local address (by default http://localhost:8501). Open it
and the page loads a joke.

## Hosted demo

The app was previously deployed on Streamlit Community Cloud:
https://randomjoke-generator-wey2rxappppotdfvcf8tntzp.streamlit.app/

Community Cloud apps sleep when nobody uses them, so the first visit can take a
little while to wake. The local setup above is the reliable way to run it.

## How it works

`app.py` is the page. `joke_client.py` calls
`https://official-joke-api.appspot.com/random_joke`, checks the response has
the `type`, `setup` and `punchline` fields, and returns it. A failed call or a
malformed response shows an error on the page instead of a traceback.

## Tests

```bash
pip install -r requirements.txt -r requirements-dev.txt
python -m pytest -q
```

The tests use a fake session, so they do not need the network. CI runs the same
command on Python 3.10 for every push and pull request.

## Layout

- `app.py` - the Streamlit page
- `joke_client.py` - the API call and response check
- `tests/` - tests for the API call

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).
