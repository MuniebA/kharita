# Contributing to kharita

Bug reports, confusing error messages and maps kharita cannot make yet are the most useful contributions at this stage. Please [open an issue](https://github.com/MuniebA/kharita/issues/new/choose) before a large pull request, so we can agree on the syntax first.

## Development copy

```bash
git clone https://github.com/MuniebA/kharita
cd kharita
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
python -m pip install -e ".[dev,demo,terrain]"
pytest
ruff check .
```

CI runs the same tests and lint on Windows and Linux with Python 3.11, 3.12 and 3.13.

## Adding or changing a utility

1. Register it in `kharita/registry.py` with its syntax, a one-line description and examples. Every example is parsed by the tests.
2. Add a row to `docs/GRAMMAR.md`; a test checks that every utility is there.
3. Regenerate the cheat sheet and the generated parts of the site:

   ```bash
   python tools/make_cheatsheet.py
   python tools/make_site.py
   ```

4. Add a line under *Unreleased* in `CHANGELOG.md`. A change to existing syntax follows the [versioning policy](CHANGELOG.md#versioning-and-the-style-syntax): keep the old spelling working with a `KharitaWarning` for one minor release.

## Documentation site

The site lives in `website/` and is built with MkDocs Material.

```bash
python -m pip install -e ".[docs]"
playwright install chromium
python tools/make_screenshots.py    # draws the example maps not drawn yet
mkdocs serve                        # http://127.0.0.1:8000
```

Each map on the site is an entry in `tools/doc_examples.py`; the pages show its code and its picture. Pushing to `main` rebuilds and publishes [kharita.space](https://kharita.space).

## Making a release (maintainer)

1. Set the version in `kharita/__init__.py` and move the *Unreleased* notes in `CHANGELOG.md` under the new version.
2. Push to `main` and wait for the tests to pass.
3. In GitHub, go to **Actions**, then **Release**, then **Run workflow** with target `testpypi`. Install it in a clean environment and check it:

   ```bash
   pip install -i https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ kharita==X.Y.Z
   ```

4. Create a GitHub release with the tag `vX.Y.Z` and the changelog notes. Publishing the release sends the package to PyPI; the workflow refuses a tag that does not match the version.
