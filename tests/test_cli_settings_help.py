from pathlib import Path

import pytest

from logmon.cli import main
from logmon.config import settings_path


@pytest.mark.parametrize("appdata", [None, "appdata%name"])
def test_monitor_help_shows_settings_path(monkeypatch, capsys, appdata):
    home = Path("home")
    monkeypatch.setattr(Path, "home", lambda: home)
    if appdata is None:
        monkeypatch.delenv("APPDATA", raising=False)
        base = home / ".config"
    else:
        monkeypatch.setenv("APPDATA", appdata)
        base = Path(appdata)

    with pytest.raises(SystemExit) as exc:
        main(["monitor", "--help"])

    assert exc.value.code == 0
    expected = base / "logmon" / "settings.json"
    assert settings_path() == expected
    assert str(expected) in capsys.readouterr().out


def test_monitor_without_settings_flag_leaves_settings_unset():
    from logmon.cli import build_parser

    assert build_parser().parse_args(["monitor"]).settings is None
