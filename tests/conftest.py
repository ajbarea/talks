"""Test-suite setup: in CI, a skip that ci-skips.toml does not name fails the run."""

pytest_plugins = ["ci_skips"]
