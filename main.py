"""A worn-out wallet files its one-line review of the person emptying it."""

import os

LINE = (
    "★★☆☆☆ Came in for toothpaste, left with an $89 kayak paddle; "
    "I now flinch every time a door chimes, and we don't own a kayak."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
