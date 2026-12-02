# Entry for "One Line for the Friday Night Hotfix" — a make.fun one-liner.
import os

TEXT = "hotfix: pushing straight to prod, no review, because the only thing between this bug and the weekend is me, and I've chosen the weekend"
LIMIT = 280


def entry() -> str:
    text = TEXT.strip()
    assert text, "hotfix message must not be empty"
    assert len(text) <= LIMIT, "hotfix message is over the 280 character limit"
    return text


def main() -> None:
    text = entry()
    targets = {"/output/entry.txt"}
    base = os.environ.get("OUTPUT_DIR")
    if base:
        targets.add(os.path.join(base, "entry.txt"))
        targets.add(os.path.join(base, "output", "entry.txt"))
    for path in sorted(targets):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
