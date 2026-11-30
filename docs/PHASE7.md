# Phase 7: Release and user testing

**Status:** built 30 Nov 2026. Package 0.1.0 builds, passes `twine check`, installs into a clean environment and passes 947 tests there (9 skipped: the docs site and the terrain extra are not in a bare install). Next: upload to TestPyPI, check on Windows and Colab, publish to PyPI, then five testers.

## Goal

Get kharita installable with `pip install kharita` and in front of five people who did not build it. The gate for v0.2: five testers each make a classified map of their own data without help. Fewer than three means the errors and docs get another pass before new features.

## What was built

| Change | Where |
| --- | --- |
| Version 0.1.0, read by the build from `kharita/__init__.py` so it is set in one place | `kharita/__init__.py`, `pyproject.toml` |
| Release metadata: description, classifiers (Alpha, Python 3.11 to 3.13, GIS, Jupyter), links to the site, source, issues and changelog | `pyproject.toml` |
| The source release holds only the package, its tests, README, changelog and licence (105 kB, without the 5 MB of site pictures) | `pyproject.toml` |
| Tests that need the site, `docs/` or the terrain extra skip cleanly in a bare install | `tests/test_site.py`, `test_cheatsheet.py`, `test_registry.py`, `test_phase6.py` |
| `CHANGELOG.md` in Keep a Changelog form, with the versioning policy for the style syntax; the same on the site | `CHANGELOG.md`, `website/project/changelog.md` |
| A new README: banner, badges, a quick start that runs anywhere (the demo data loads from GitHub), its real output, a nine-map gallery, a basemap strip, error examples. Images and links are absolute, so they also show on PyPI | `README.md`, `docs/images/` |
| Release workflow with PyPI trusted publishing: build, `twine check`, a clean install, then TestPyPI on demand or PyPI when a GitHub release is published; refuses a tag that does not match the version | `.github/workflows/release.yml` |
| Issue forms: bug report, feature request, tester feedback | `.github/ISSUE_TEMPLATE/` |
| The tester brief: one task, no help, note every point of friction | `docs/TESTERS.md` |
| Contributing guide, including how to release | `CONTRIBUTING.md` |
| Release check notebook for a clean Windows environment and Colab | `notebooks/07_release_check.ipynb` |
| Site moved to kharita.space; install page and FAQ now say `pip install kharita` | `mkdocs.yml`, `website/` |

## Decisions

- **Trusted publishing, no tokens.** PyPI trusts this repository's `release.yml` through GitHub's OpenID Connect, so there is no API token to store, leak or rotate.
- **TestPyPI first, by hand.** A PyPI version can never be reused, even after deletion, so every release goes to TestPyPI and through the release check notebook first.
- **The syntax policy.** Until 1.0, minor releases may change the syntax, but every change is in the changelog with both spellings, and the old spelling keeps working with a warning for one minor release. Patch releases never change it.
- **The ramp count.** The site and README said "about 160" or "about 170" ramps; there are 149 named ramps (144 plus five aliases). Corrected everywhere to "about 150" or "149".
- **README images come from the repository** (`raw.githubusercontent.com`), not the site, so they still work if the domain lapses and render on PyPI.
- **`spike_out/` is ignored.** It held a scratch export that was committed by accident; remove it from the repository with `git rm -r --cached spike_out`.

## One-time setup (Munieb)

1. Create accounts on [pypi.org](https://pypi.org/account/register/) and [test.pypi.org](https://test.pypi.org/account/register/) (separate accounts), with two-factor authentication on both.
2. On each, add a **pending trusted publisher** (Account settings, Publishing, Add a new pending publisher, GitHub tab):

   | Field | PyPI | TestPyPI |
   | --- | --- | --- |
   | PyPI project name | `kharita` | `kharita` |
   | Owner | `MuniebA` | `MuniebA` |
   | Repository name | `kharita` | `kharita` |
   | Workflow name | `release.yml` | `release.yml` |
   | Environment name | `pypi` | `testpypi` |

3. In GitHub, Settings, Pages: tick **Enforce HTTPS** for kharita.space.

## Release steps

1. Push this phase to `main`; wait for CI and the docs to go green.
2. Actions, Release, Run workflow, target `testpypi`.
3. Run `notebooks/07_release_check.ipynb` in a clean Windows environment and in Colab with `SOURCE = "testpypi"`; fill in its table.
4. Releases, Draft a new release: tag `v0.1.0` (create it on publish), title `kharita 0.1.0`, the 0.1.0 notes from the changelog. Publish. The workflow sends it to PyPI.
5. Run the release check notebook once more in Colab with `SOURCE = "pypi"`, and check the PyPI page shows the README with its pictures.

## Testing with users

- Send five people `docs/TESTERS.md`: classmates, GIS forums, the Lonboard discussions on GitHub.
- Each makes a classified map of their own data without help, noting every point of friction, and sends it back on the tester feedback form.
- Every friction point goes into one issue list, labelled `feedback`; that list is the v0.2 backlog for errors and docs.

## How to verify

```bash
python -m pip install -e ".[dev,docs,terrain]"
pytest
ruff check .
python -m build && python -m twine check dist/*
mkdocs build --strict
```
