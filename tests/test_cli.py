import pytest
from click.testing import CliRunner

from everything_is_tokens import cli


def test_a_mac_checks_scores_but_never_saves_one(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(cli.sys, "platform", "darwin")
    for command in (["score"], ["calibrate", "name", "org/repo"]):
        result = CliRunner().invoke(cli.main, command)
        assert result.exit_code == 1
        assert "Saved scores all come from NVIDIA GPUs" in result.output


def test_find_and_collect_run_the_sources_in_use_unless_one_is_named(monkeypatch: pytest.MonkeyPatch) -> None:
    ran: list[tuple[str, ...]] = []
    monkeypatch.setattr(cli.collect, "find", lambda _month, names, _limit: ran.append(tuple(names)))
    monkeypatch.setattr(cli.collect, "fetch", lambda _month, names: ran.append(tuple(names)))
    for command in (["find"], ["collect"], ["find", "wikipedia"]):
        result = CliRunner().invoke(cli.main, [*command, "--month", "2026-11"])
        assert result.exit_code == 0, result.output
    assert ran == [("substack",), ("substack",), ("wikipedia",)]
    assert set(cli.collect.IN_USE) <= set(cli.collect.SOURCES)
