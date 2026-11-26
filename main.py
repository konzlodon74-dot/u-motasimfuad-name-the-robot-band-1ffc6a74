"""Write the robot band name + hit song line to /output/entry.txt."""

from pathlib import Path

LINE = "I Am Not a Robot — hit: 'Select All Squares With My Heart In Them'"


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
