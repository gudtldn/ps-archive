"""WA가 났을 때 기대 출력과 실제 출력이 어디서 갈리는지 보여 줍니다.

저지처럼 같은 번호의 줄끼리 비교합니다. LCS 기반 diff보다 판정 기준과 맞고,
같은 줄이 수없이 반복되는 출력에서도 O(n)으로 끝납니다.
"""

from dataclasses import dataclass
from enum import Enum

from rich.text import Text

from solve.runner import normalize_output

CONTEXT_LINES = 2
MAX_DIFF_LINES = 40
MAX_LINE_CHARS = 120
ELLIPSIS = "…"

_STYLE = {"same": "dim", "-": "red", "+": "green"}


class LineKind(Enum):
    SAME = " "
    EXPECTED = "-"
    ACTUAL = "+"
    SKIP = ELLIPSIS


@dataclass(frozen=True)
class DiffLine:
    kind: LineKind
    lineno: int
    text: str
    # 반대쪽과 다른 구간 [start, end). 같은 줄이나 SKIP이면 None입니다.
    changed: tuple[int, int] | None = None


_SKIP = DiffLine(LineKind.SKIP, 0, "")


def _split(text: str) -> list[str]:
    normalized = normalize_output(text)
    return normalized.split("\n") if normalized else []


def _changed_range(line: str, other: str | None) -> tuple[int, int]:
    """처음 다른 글자부터 마지막 다른 글자까지의 구간을 돌려줍니다."""
    if other is None:
        return (0, len(line))
    shorter = min(len(line), len(other))
    prefix = 0
    while prefix < shorter and line[prefix] == other[prefix]:
        prefix += 1
    max_suffix = shorter - prefix
    suffix = 0
    while suffix < max_suffix and line[-1 - suffix] == other[-1 - suffix]:
        suffix += 1
    return (prefix, len(line) - suffix)


def diff_outputs(expected: str, actual: str, context: int = CONTEXT_LINES) -> list[DiffLine]:
    exp, act = _split(expected), _split(actual)
    total = max(len(exp), len(act))

    def at(lines: list[str], i: int) -> str | None:
        return lines[i] if i < len(lines) else None

    differing = [i for i in range(total) if at(exp, i) != at(act, i)]
    shown = sorted({j for i in differing for j in range(max(0, i - context), min(total, i + context + 1))})

    result: list[DiffLine] = []
    previous: int | None = None
    for i in shown:
        if previous is not None and i != previous + 1:
            result.append(_SKIP)
        e, a = at(exp, i), at(act, i)
        if e == a:
            result.append(DiffLine(LineKind.SAME, i + 1, e or ""))
        else:
            if e is not None:
                result.append(DiffLine(LineKind.EXPECTED, i + 1, e, _changed_range(e, a)))
            if a is not None:
                result.append(DiffLine(LineKind.ACTUAL, i + 1, a, _changed_range(a, e)))
        previous = i
    return result


def first_difference(lines: list[DiffLine]) -> int | None:
    return next((line.lineno for line in lines if line.kind in (LineKind.EXPECTED, LineKind.ACTUAL)), None)


def _clip(text: str, changed: tuple[int, int] | None, width: int) -> tuple[str, tuple[int, int] | None]:
    """긴 줄은 바뀐 위치 주변만 남기고 잘린 쪽에 말줄임표를 붙입니다."""
    if len(text) <= width:
        return text, changed
    anchor = changed[0] if changed else 0
    start = max(0, anchor - width // 4)
    end = min(len(text), start + width)
    start = max(0, end - width)

    head = ELLIPSIS if start > 0 else ""
    tail = ELLIPSIS if end < len(text) else ""
    clipped = head + text[start:end] + tail
    if changed is None:
        return clipped, None
    offset = len(head) - start
    lo = min(max(changed[0], start), end) + offset
    hi = min(max(changed[1], start), end) + offset
    return clipped, (lo, hi)


def _render_line(line: DiffLine, number_width: int, max_width: int) -> Text:
    if line.kind is LineKind.SKIP:
        return Text(f"  {ELLIPSIS}", style="dim")
    style = _STYLE["same"] if line.kind is LineKind.SAME else _STYLE[line.kind.value]
    text, changed = _clip(line.text, line.changed, max_width)

    rendered = Text(f"  {line.kind.value} {line.lineno:>{number_width}}   ", style=style)
    body = Text(text, style=style)
    if changed and changed[0] < changed[1]:
        body.stylize(f"bold reverse {style}", *changed)
    rendered.append_text(body)
    return rendered


def render_diff(lines: list[DiffLine], max_lines: int | None = MAX_DIFF_LINES, max_width: int = MAX_LINE_CHARS) -> Text:
    """`- 기대`, `+ 출력` 형식으로 그립니다. 출력 내용은 rich 마크업으로 해석하지 않습니다."""
    visible = lines if max_lines is None else lines[:max_lines]
    number_width = len(str(max((line.lineno for line in visible), default=0)))
    rendered = Text("\n").join(_render_line(line, number_width, max_width) for line in visible)
    hidden = len(lines) - len(visible)
    if hidden:
        rendered.append(f"\n  {ELLIPSIS} {hidden}줄 생략 (-v로 전체 보기)", style="dim")
    return rendered
