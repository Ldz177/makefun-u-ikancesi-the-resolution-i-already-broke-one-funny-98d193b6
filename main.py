"""Write one funny line about a New Year resolution already broken."""

import os

LINE = (
    "New Year's resolution: no yelling at my kids. 7:22 a.m.: "
    "\"WHO PUT GLITTER IN THE TOASTER?\" Our dog is now in witness protection."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
