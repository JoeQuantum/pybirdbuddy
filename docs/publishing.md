# Publishing pybirdbuddy-plus

The 0.4.0 release gives the fork its own distribution name. Imports, the
read-only insights API and the postcard client stay unchanged. Upstream
authorship and the MIT-0 license are preserved.

1. Register a pending GitHub publisher at <https://pypi.org/manage/account/publishing/>
   for `pybirdbuddy-plus`, owner `JoeQuantum`, repository `pybirdbuddy`,
   workflow `publish.yml`, environment `pypi`. Restrict that GitHub environment
   to release tags and protect tags against unauthorized pushes.
2. Update the version in `pyproject.toml` and the installation example. Run
   `make check` and `make check-dist` on a clean checkout. Inspect both archives.
3. Push a stable `vX.Y.Z` tag at the verified client commit. The workflow tests
   both supported Python endpoints and builds the wheel from the sdist.
   Only the final publish job receives OIDC permission. It uses the checked
   distributions without checking out or executing the repository.
4. Verify the PyPI file hashes against the workflow artifacts. In a fresh
   virtual environment, run `python -m pip install pybirdbuddy-plus==X.Y.Z`,
   `python -m pip check` and `python -I -c "from birdbuddy.client import BirdBuddy"`
   before releasing the HA consumer. Never reuse a published version.
