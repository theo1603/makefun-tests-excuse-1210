"""Write one honest no-tests-run reply line to /output/entry.txt."""

import os

LINE = (
    "No. I promoted production to QA — it has real users, real data, "
    "and now, real bug reports with my name on them."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    for directory in ("/output", "./output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE)
            break
        except OSError:
            continue
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
