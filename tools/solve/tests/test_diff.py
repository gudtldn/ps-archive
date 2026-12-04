from solve.diff import DiffLine, LineKind, diff_outputs, first_difference, render_diff


def kinds(lines: list[DiffLine]) -> list[tuple[str, int, str]]:
    return [(line.kind.value, line.lineno, line.text) for line in lines]


class TestDiffOutputs:
    def test_marks_differing_line_with_context(self) -> None:
        expected = "1\n2\n3\n4\n5\n6\n7"
        actual = "1\n2\n3\n9\n5\n6\n7"

        lines = diff_outputs(expected, actual, context=1)

        assert kinds(lines) == [
            (" ", 3, "3"),
            ("-", 4, "4"),
            ("+", 4, "9"),
            (" ", 5, "5"),
        ]

    def test_ignores_trailing_whitespace_and_crlf_like_judge(self) -> None:
        lines = diff_outputs("1 2 \r\n3\r\n\r\n", "1 2\n4\n", context=0)

        assert kinds(lines) == [("-", 2, "3"), ("+", 2, "4")]

    def test_missing_and_extra_lines(self) -> None:
        assert kinds(diff_outputs("1\n2\n3", "1", context=0)) == [("-", 2, "2"), ("-", 3, "3")]
        assert kinds(diff_outputs("1", "1\n2", context=0)) == [("+", 2, "2")]

    def test_empty_actual_output(self) -> None:
        assert kinds(diff_outputs("42", "", context=0)) == [("-", 1, "42")]

    def test_separates_distant_hunks_with_skip(self) -> None:
        expected = "\n".join(str(i) for i in range(10))
        actual = expected.replace("1", "x").replace("8", "y")

        lines = diff_outputs(expected, actual, context=0)

        assert [line.kind for line in lines] == [
            LineKind.EXPECTED,
            LineKind.ACTUAL,
            LineKind.SKIP,
            LineKind.EXPECTED,
            LineKind.ACTUAL,
        ]

    def test_highlights_changed_range_inside_line(self) -> None:
        expected_line, actual_line = diff_outputs("1 2 3 4", "1 5 3 4", context=0)

        assert expected_line.changed == (2, 3)
        assert actual_line.changed == (2, 3)

    def test_changed_range_with_different_lengths(self) -> None:
        expected_line, actual_line = diff_outputs("abc", "abXYc", context=0)

        assert expected_line.changed == (2, 2)
        assert actual_line.changed == (2, 4)

    def test_line_only_on_one_side_is_fully_changed(self) -> None:
        (extra,) = diff_outputs("", "hello", context=0)

        assert extra.changed == (0, 5)

    def test_first_difference(self) -> None:
        assert first_difference(diff_outputs("a\nb\nc", "a\nb\nX")) == 3


class TestRenderDiff:
    def test_renders_markers_and_line_numbers(self) -> None:
        rendered = render_diff(diff_outputs("1\n2", "1\n3", context=1)).plain

        assert rendered.splitlines() == [
            "    1   1",
            "  - 2   2",
            "  + 2   3",
        ]

    def test_brackets_are_not_treated_as_markup(self) -> None:
        rendered = render_diff(diff_outputs("[1, 2]", "[red]x[/red]", context=0)).plain

        assert "[1, 2]" in rendered
        assert "[red]x[/red]" in rendered

    def test_truncates_long_diff(self) -> None:
        expected = "\n".join("0" for _ in range(100))
        actual = "\n".join("1" for _ in range(100))

        rendered = render_diff(diff_outputs(expected, actual), max_lines=10).plain.splitlines()

        assert len(rendered) == 11
        assert "190줄 생략" in rendered[-1]

    def test_clips_long_line_around_change(self) -> None:
        expected = " ".join(["7"] * 500) + " 1"
        actual = " ".join(["7"] * 500) + " 2"

        rendered = render_diff(diff_outputs(expected, actual), max_width=40).plain.splitlines()

        assert all(len(line) <= 40 + 12 for line in rendered)
        assert rendered[0].rstrip().endswith("7 1")
        assert rendered[1].rstrip().endswith("7 2")
        assert "…" in rendered[0]
