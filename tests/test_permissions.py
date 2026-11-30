import os
from pathlib import Path

from google_workspace.auth import _write_private


def test_write_private_enforces_owner_only_permissions(tmp_path: Path):
    config = tmp_path / "config"
    target = config / "token.json"
    previous = os.umask(0)
    try:
        _write_private(target, "synthetic-token")
    finally:
        os.umask(previous)

    assert (config.stat().st_mode & 0o777) == 0o700
    assert (target.stat().st_mode & 0o777) == 0o600


def test_write_private_tightens_existing_file_before_rewrite(tmp_path: Path):
    target = tmp_path / "token.json"
    target.write_text("old")
    target.chmod(0o644)

    _write_private(target, "new")

    assert target.read_text() == "new"
    assert (target.stat().st_mode & 0o777) == 0o600
