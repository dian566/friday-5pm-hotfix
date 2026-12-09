#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes a single git commit subject for a Friday 17:00 production hotfix
to /output/entry.txt. The line names what broke (the Friday deploy wiped
live sessions) and that it is fixed (rolled back, prod stable again),
in as few hard words as possible. The humour comes from the hour itself:
a Friday 5 PM deploy, the one deploy nobody should have shipped.
"""

ENTRY = "hotfix: Friday deploy wiped live sessions; rolled back, prod stable again"


def validate(line: str) -> None:
    """Enforce the kit gate: 1-100 chars of UTF-8 text, exactly one line,
    a valid commit subject that names what broke and that it is fixed."""
    assert line == line.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 100, f"entry must be 1-100 chars, got {len(line)}"
    assert line.startswith("hotfix: "), "commit subject must start with a type prefix"
    assert "Friday" in line, "humour must come from the hour itself"
    for word in ("wiped", "rolled back", "stable"):
        assert word in line, f"entry must name what broke and the fix ({word} missing)"
    assert line.encode("utf-8"), "entry must be valid UTF-8 text"


def main() -> None:
    validate(ENTRY)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
