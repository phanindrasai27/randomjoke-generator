# Contributing

A small Streamlit app that shows a random joke from the public
[official-joke-api](https://official-joke-api.appspot.com/). Bug reports and
small, focused pull requests are welcome.

## Getting set up

1. Fork the repository and clone your fork.
2. Install the dependencies:

   ```bash
   pip install -r requirements.txt -r requirements-dev.txt
   ```

3. Run the tests:

   ```bash
   python -m pytest -q
   ```

4. Run the app:

   ```bash
   streamlit run app.py
   ```

The tests never call the joke API; they use a fake session, so they run
offline.

## What a pull request should contain

- One change, described in the pull request body: what it changes and why.
- A test in `tests/` for any change to `joke_client.py`.
- The tests passing locally. CI runs the same command on Python 3.10.
- No new dependency unless the change needs it; say why in the pull request.

## Review

This is a personal project, so review happens when time allows. There is no
guaranteed turnaround.

## Scope

The app depends on a third-party public API. Changes to that API, or the API
being down, are not bugs in this repository.
