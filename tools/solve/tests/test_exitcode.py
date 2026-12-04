import signal
import sys
from pathlib import Path

import pytest

from solve.exitcode import describe_exit
from solve.runner import Verdict, run_case


class TestDescribeExit:
    @pytest.mark.parametrize(
        ("code", "label"),
        [
            (0xC0000005, "메모리 접근 위반"),
            (0xC00000FD, "스택 오버플로"),
            (0xC0000094, "정수 0으로 나누기"),
            (0xC0000409, "스택 버퍼 오버런"),
        ],
    )
    def test_windows_ntstatus(self, code: int, label: str) -> None:
        reason = describe_exit(code, windows=True)

        assert label in reason
        assert f"0x{code:08X}" in reason

    def test_windows_status_given_as_signed_int(self) -> None:
        signed = 0xC0000005 - (1 << 32)

        assert "메모리 접근 위반" in describe_exit(signed, windows=True)

    def test_posix_signal(self) -> None:
        reason = describe_exit(-signal.SIGSEGV, windows=False)

        assert "SIGSEGV" in reason
        assert "메모리 접근 위반" in reason

    def test_posix_unknown_signal_still_named(self) -> None:
        assert "SIGTERM" in describe_exit(-signal.SIGTERM, windows=False)

    def test_abort_code_on_windows_only(self) -> None:
        assert "abort" in describe_exit(3, windows=True)
        assert describe_exit(3, windows=False) == "종료 코드 3"

    def test_rust_panic(self) -> None:
        assert "panic" in describe_exit(101, windows=True)

    def test_unknown_code(self) -> None:
        assert describe_exit(1, windows=True) == "종료 코드 1"


def test_run_case_keeps_exit_code(tmp_path: Path) -> None:
    command = [sys.executable, "-c", "import sys; sys.exit(7)"]

    result = run_case(command, "1", "", "", timeout=10, cwd=tmp_path)

    assert result.verdict is Verdict.RTE
    assert result.exit_code == 7
