# Changelog

All notable changes to this project are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Offline tests for the joke fetch, run by CI on every push and pull request.
- Contributor guide, issue template, pull request template and this changelog.
- Weekly dependency update pull requests for pip and GitHub Actions.

### Changed

- The API call moved out of `app.py` into `joke_client.py`, which checks the
  response has the fields the page shows.
- A failed fetch or a malformed response now shows an error in the page
  instead of a traceback.
- `requests` and `streamlit` are pinned to the versions the app was tested
  with.
- The **Another joke** button now reloads the page, so it fetches a new joke;
  before, it did nothing.
