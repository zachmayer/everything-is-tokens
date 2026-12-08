import pytest
from click.testing import CliRunner

from everything_is_tokens import cli


def test_a_mac_reproduces_scores_but_never_saves_one(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(cli.sys, "platform", "darwin")
    for command in (["score"], ["calibrate", "name", "org/repo"]):
        result = CliRunner().invoke(cli.main, command)
        assert result.exit_code == 1
        assert "Saved scores all come from NVIDIA GPUs" in result.output
