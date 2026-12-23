# Changelog

All notable changes to this project are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Offline tests for the joke fetch and for the page, run by CI on pushes to
  `main` and on pull requests.
- Contributor guide, issue template, pull request template and this changelog.
- Weekly dependency update pull requests for pip and GitHub Actions.

### Changed

- The API call moved out of `app.py` into `joke_client.py`, which checks the
  response is one object with non-empty text in the fields the page shows.
- A failed fetch or a malformed response now shows an error in the page
  instead of a traceback.
- `requests` and `streamlit` are pinned to the versions the app was tested
  with.
- The **Another joke** button moved above the fetch and no longer forces an
  extra rerun, so a click fetches exactly one joke; before, it did nothing. The
  button stays on the page when a fetch fails, so a retry needs no reload.
- The joke setup is rendered as a heading instead of raw HTML built from the
  API response.
