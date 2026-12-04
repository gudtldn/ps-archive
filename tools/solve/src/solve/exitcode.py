"""RTE의 종료 코드를 원인으로 풀어 줍니다.

C++ 세그폴트처럼 stderr가 비어 있는 런타임 에러는 종료 코드가 유일한 단서입니다.
Windows는 NTSTATUS(0xC0000005 등)를, POSIX는 시그널 번호를 음수로 돌려줍니다.
"""

import os
import signal

# NTSTATUS → (원인, 흔한 이유)
_NTSTATUS: dict[int, tuple[str, str]] = {
    0xC0000005: ("메모리 접근 위반", "배열 범위 초과나 널 포인터 접근일 수 있음"),
    0xC00000FD: ("스택 오버플로", "재귀가 너무 깊을 수 있음"),
    0xC0000094: ("정수 0으로 나누기", ""),
    0xC0000095: ("정수 오버플로", "INT_MIN / -1 같은 나눗셈일 수 있음"),
    0xC000001D: ("잘못된 명령어", "__builtin_trap이나 도달하면 안 되는 코드일 수 있음"),
    0xC0000409: ("스택 버퍼 오버런 또는 즉시 종료", "abort·assert 실패·처리 안 된 예외일 수 있음"),
    0xC0000135: ("DLL을 찾을 수 없음", "런타임 라이브러리가 PATH에 없을 수 있음"),
}

# 시그널 이름 → (원인, 흔한 이유)
_SIGNALS: dict[str, tuple[str, str]] = {
    "SIGSEGV": ("메모리 접근 위반", "배열 범위 초과나 널 포인터 접근일 수 있음"),
    "SIGBUS": ("잘못된 메모리 접근", "정렬되지 않은 접근이나 스택 오버플로일 수 있음"),
    "SIGFPE": ("산술 오류", "정수 0으로 나누기일 수 있음"),
    "SIGABRT": ("abort 호출", "assert 실패나 처리 안 된 예외일 수 있음"),
    "SIGILL": ("잘못된 명령어", "__builtin_trap이나 도달하면 안 되는 코드일 수 있음"),
    "SIGKILL": ("강제 종료", "메모리 초과로 OS가 종료했을 수 있음"),
}

# 이 값들은 다른 플랫폼에서는 그냥 `exit(n)`일 수 있어서 따로 다룹니다.
_MINGW_ABORT_CODE = 3
_RUST_PANIC_CODE = 101

# POSIX 시그널 번호는 이 범위 안에 있습니다. 더 작은 음수는 부호 있는 NTSTATUS로 봅니다.
_MAX_SIGNAL = 64


def _format(label: str, code_text: str, hint: str) -> str:
    return f"{label} ({code_text})" + (f" — {hint}" if hint else "")


def _describe_signal(number: int) -> str | None:
    try:
        name = signal.Signals(number).name
    except ValueError:
        return None
    label, hint = _SIGNALS.get(name, ("시그널로 종료", ""))
    return _format(label, name, hint)


def describe_exit(code: int, windows: bool = os.name == "nt") -> str:
    """0이 아닌 종료 코드를 사람이 읽을 수 있는 원인으로 바꿉니다."""
    if not windows and -_MAX_SIGNAL <= code < 0:
        described = _describe_signal(-code)
        if described:
            return described

    status = code & 0xFFFFFFFF
    if status in _NTSTATUS:
        label, hint = _NTSTATUS[status]
        return _format(label, f"0x{status:08X}", hint)
    if windows and code == _MINGW_ABORT_CODE:
        return _format("abort 호출", f"종료 코드 {code}", "assert 실패나 처리 안 된 예외일 수 있음")
    if code == _RUST_PANIC_CODE:
        return _format("Rust panic", f"종료 코드 {code}", "stderr에 위치가 나옴")
    return f"종료 코드 {code}"
