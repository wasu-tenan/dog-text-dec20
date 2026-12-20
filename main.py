"""The funniest text a dog would send its owner.

Biscuit reports for duty: the mailman at 9:04, 47 barks, a house that
survived, and one left AirPod taken as payment. Cheese is still owed.
"""

from pathlib import Path

TEXT_FROM_BISCUIT = (
    "hi, it's Biscuit: mailman came at 9:04, I barked 47 times, house "
    "survived, I ate your left AirPod as payment. we're even, bring cheese."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARACTERS = 160


def check_length(line: str) -> None:
    if not 1 <= len(line) <= MAX_CHARACTERS:
        raise ValueError(f"dog text is {len(line)} characters, limit is 160")


def write_entry() -> None:
    check_length(TEXT_FROM_BISCUIT)
    print(f"writing {len(TEXT_FROM_BISCUIT)}-character dog text to {OUTPUT_PATH}")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(TEXT_FROM_BISCUIT + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
