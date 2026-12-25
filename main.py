"""Print the toaster's one-sentence excuse and save it to a file.

This script is the complete entry for a make.fun contest that asks
for a single sentence from a toaster explaining the burnt toast.
Running it prints the sentence and writes it to /output/entry.txt.
"""

from pathlib import Path

TEXT = (
    "You turned my dial to charcoal, wandered off to find your keys, "
    "and now act shocked; I followed orders, you followed a notification."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
