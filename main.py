"""Entry program: one-line dying-laptop joke for make.fun."""
from pathlib import Path

LINE = (
    "1%, flickering: Lailaizi is 1.75 kg, wears Mili's old coat, "
    "and is not in the shop name — I kept her secret."
)


def get_line():
    # True household: 1.75 kg Lailaizi wears hand-me-downs and
    # is not in the shop name, which honours the first two dogs.
    if not 1 <= len(LINE) <= 120:
        raise ValueError("line must be 1-120 characters")
    if "\n" in LINE:
        raise ValueError("line must be one line")
    return LINE


def main():
    text = get_line()
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
