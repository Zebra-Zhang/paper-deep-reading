#!/usr/bin/env python3
"""Validate UTF-8 encoding and renderer-safe Markdown math delimiters."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


FORBIDDEN_DELIMITERS = (r"\(", r"\)", r"\[", r"\]")
MOJIBAKE_MARKERS = ("锟斤拷", "ï¿½", "â€™", "â€œ", "â€\x9d")
LATEX_COMMAND = re.compile(
    r"\\(?:begin|end|frac|sum|min|max|mathbb|mathcal|operatorname|partial|"
    r"hat|tilde|phi|psi|ell|quad|qquad|lVert|rVert|top)\b"
)


def braces_balanced(expression: str) -> bool:
    depth = 0
    for index, character in enumerate(expression):
        if character == "{" and (index == 0 or expression[index - 1] != "\\"):
            depth += 1
        elif character == "}" and (index == 0 or expression[index - 1] != "\\"):
            depth -= 1
            if depth < 0:
                return False
    return depth == 0


def validate(path: Path) -> list[str]:
    errors: list[str] = []
    try:
        raw = path.read_bytes()
        text = raw.decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        return [f"not valid UTF-8: {exc}"]

    if raw.startswith(b"\xef\xbb\xbf"):
        errors.append("file starts with a UTF-8 BOM; save as UTF-8 without BOM")
    if "\ufffd" in text:
        errors.append("contains Unicode replacement character U+FFFD")
    if "\x00" in text:
        errors.append("contains NUL bytes")
    for marker in MOJIBAKE_MARKERS:
        if marker in text:
            errors.append(f"contains probable mojibake marker {marker!r}")

    lines = text.splitlines()
    in_fence = False
    display_open_line: int | None = None
    display_content: list[str] = []
    for line_number, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        check_line = re.sub(r"`[^`]*`", "", line)
        if stripped in {"[", "]"}:
            errors.append(
                f"line {line_number}: bare {stripped!r} looks like a broken display-math delimiter"
            )
        for delimiter in FORBIDDEN_DELIMITERS:
            if delimiter in check_line:
                errors.append(
                    f"line {line_number}: forbidden math delimiter {delimiter!r}; use $ or $$"
                )

        if "$$" in check_line:
            if check_line.strip() != "$$":
                errors.append(
                    f"line {line_number}: display $$ must be the only content on its line"
                )
            elif display_open_line is None:
                display_open_line = line_number
                display_content = []
                if line_number > 1 and lines[line_number - 2].strip():
                    errors.append(
                        f"line {line_number}: add a blank line before display math"
                    )
            else:
                if not braces_balanced("\n".join(display_content)):
                    errors.append(
                        f"lines {display_open_line}-{line_number}: unbalanced braces in display math"
                    )
                display_open_line = None
                if line_number < len(lines) and lines[line_number].strip():
                    errors.append(
                        f"line {line_number}: add a blank line after display math"
                    )
            continue

        if display_open_line is not None:
            display_content.append(line)
        else:
            unescaped_dollars = re.findall(r"(?<!\\)\$", check_line)
            if len(unescaped_dollars) % 2:
                errors.append(f"line {line_number}: unbalanced inline $ delimiter")
                continue

            inline_math = re.findall(r"(?<!\\)\$(.+?)(?<!\\)\$", check_line)
            for expression in inline_math:
                if not braces_balanced(expression):
                    errors.append(
                        f"line {line_number}: unbalanced braces in inline math"
                    )
            prose = re.sub(r"(?<!\\)\$(.+?)(?<!\\)\$", "", check_line)
            command = LATEX_COMMAND.search(prose)
            if command:
                errors.append(
                    f"line {line_number}: LaTeX command {command.group(0)!r} is outside math delimiters"
                )

    if in_fence:
        errors.append("unclosed fenced code block")
    if display_open_line is not None:
        errors.append(f"display math opened at line {display_open_line} is not closed")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate UTF-8 Markdown and renderer-safe math delimiters."
    )
    parser.add_argument("path", type=Path, help="Markdown file to validate")
    args = parser.parse_args()

    if not args.path.is_file():
        print(f"error: file not found: {args.path}", file=sys.stderr)
        return 2

    errors = validate(args.path)
    if errors:
        for error in errors:
            print(f"error: {error}", file=sys.stderr)
        return 1

    print(f"Markdown validation passed: {args.path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
