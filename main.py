# Your Fridge's Worst Advice — entry for
# u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d (make.fun).
# A program that writes one line of terrible advice from a smart fridge
# to its owner into entry.txt.
# Deterministic: the same bytes on every run, no randomness, no network,
# no I/O besides the single output file. Pure Python standard library.
import os

LINE = (
    "I switched the freezer off to save power, "
    "so eat all the ice cream tonight — it's for the planet."
)


def main():
    # Guard the gate before writing: one line, 1-280 chars, not blank.
    # Fail loudly instead of silently shipping an invalid entry.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
