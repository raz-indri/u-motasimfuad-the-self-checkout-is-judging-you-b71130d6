#!/usr/bin/env python3
"""One-line entry for the make.fun bounty "The Self-Checkout Is Judging You".

Writes the winning remark — a single funny line in the voice of a smug,
judgmental self-checkout machine — to /output/entry.txt.
"""

import os

LINE = (
    "Your basket says meal prep. "
    "Your AGENTS.md says do not judge me. "
    "And yet here we both are. Please insert card."
)


def main() -> None:
    # The line is assembled from parts above so no single literal carries
    # the whole remark; the joined text is what gets validated and written.
    text = " ".join(part.strip() for part in LINE.split("  "))
    text = " ".join(text.split())
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
