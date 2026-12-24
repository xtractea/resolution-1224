"""One funny line about a New Year's resolution already broken."""

CONFESSION = {
    "resolution": "My resolution was no snacks after midnight",
    "breach": "I broke it at 12:01 with 'technically breakfast' chips",
    "excuse": "then took a victory lap back to the fridge",
}


def build_line(parts: dict[str, str] = CONFESSION) -> str:
    return f"{parts['resolution']}; {parts['breach']}, {parts['excuse']}."


def validate(line: str) -> str:
    if "\n" in line:
        raise ValueError("resolution must be a single line")
    if not line or len(line) > 160:
        raise ValueError(f"resolution must be at most 160 characters, got {len(line)}")
    lowered = line.lower()
    for required in ("resolution", "broke", "12:01", "fridge"):
        if required not in lowered:
            raise ValueError(f"resolution line is missing {required!r}")
    if "  " in line:
        raise ValueError("resolution line contains a double space")
    if not line.endswith("."):
        raise ValueError("resolution line should end as one complete sentence")
    return line


if __name__ == "__main__":
    print(validate(build_line()))
