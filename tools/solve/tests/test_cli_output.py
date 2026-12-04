import pytest

from solve.cli import STDERR_TAIL_LINES, _show_result
from solve.runner import CaseResult, Verdict

PANIC = "\n".join(f"frame {i}" for i in range(30)) + "\nthread 'main' panicked at [src/main.rs:3]"


def result(verdict: Verdict, stderr: str = PANIC) -> CaseResult:
    return CaseResult("1", verdict, 0.01, "1", "1" if verdict is Verdict.AC else "", stderr)


def test_rte_shows_stderr_tail_without_verbose(capsys: pytest.CaptureFixture[str]) -> None:
    _show_result(result(Verdict.RTE), verbose=False)

    out = capsys.readouterr().out
    assert "thread 'main' panicked at [src/main.rs:3]" in out
    assert f"frame {30 - STDERR_TAIL_LINES + 1}" in out
    assert f"frame {30 - STDERR_TAIL_LINES}\n" not in out


def test_rte_with_verbose_shows_more_stderr(capsys: pytest.CaptureFixture[str]) -> None:
    _show_result(result(Verdict.RTE), verbose=True)

    assert "frame 0" in capsys.readouterr().out


def test_rte_shows_exit_reason(capsys: pytest.CaptureFixture[str]) -> None:
    crashed = CaseResult("1", Verdict.RTE, 0.01, "1", "", "", exit_code=0xC00000FD)

    _show_result(crashed, verbose=False)

    out = capsys.readouterr().out
    assert "원인:" in out
    assert "스택 오버플로" in out


def test_wa_hides_stderr_without_verbose(capsys: pytest.CaptureFixture[str]) -> None:
    _show_result(result(Verdict.WA), verbose=False)

    assert "panicked" not in capsys.readouterr().out


def test_ac_shows_nothing_but_verdict(capsys: pytest.CaptureFixture[str]) -> None:
    _show_result(result(Verdict.AC), verbose=True)

    assert capsys.readouterr().out.strip().splitlines() == ["#1   AC  0.01s"]
