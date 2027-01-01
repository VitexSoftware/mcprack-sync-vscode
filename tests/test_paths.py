"""Where the client keeps its files, Windows included."""

from pathlib import Path

import pytest

from mcprack_sync_vscode import  paths


@pytest.fixture
def home(tmp_path, monkeypatch):
    monkeypatch.setattr(Path, "home", lambda: tmp_path)
    for name in ("HERMES_HOME", "CLINE_DIR", "CODEX_HOME", "VIBE_HOME", "XDG_CONFIG_HOME",
                 "OMP_PROFILE", "PI_PROFILE", "PI_CONFIG_DIR", "PI_CODING_AGENT_DIR"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("APPDATA", str(tmp_path / "Roaming"))
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path / "Local"))
    return tmp_path


def test_vscode_on_windows(home, monkeypatch):
    monkeypatch.setattr(paths.sys, "platform", "win32")
    assert paths.vscode_config_path() == home / "Roaming" / "Code" / "User" / "mcp.json"
