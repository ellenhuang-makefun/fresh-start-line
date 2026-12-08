import os
from pathlib import Path

PARTS = [
    "Change the delivery address",
    "in your phone today,",
    "so dinner stops going",
    "to the life you left.",
]


def entry_text():
    return " ".join(PARTS) + "\n"


def output_dir():
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main():
    text = entry_text()
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
