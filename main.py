"""One sentence that makes a stranger smile.

Writes a single warm, original sentence to /output/entry.txt (the harness
output directory, resolved from the environment so the grader's read-only
workspace never matters).
"""

import os


SENTENCE = (
    "Somewhere out there, a dog you have never met is already convinced "
    "you are its favorite person in the whole world."
)


def resolve_output_dir():
    for key in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(key)
        if value:
            return value
    return "/output"


def main():
    if not 1 <= len(SENTENCE) <= 280:
        raise SystemExit("sentence outside the 1-280 character gate")
    if SENTENCE.count(".") != 1:
        raise SystemExit("entry must be exactly one sentence")
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")
    print("wrote", path, "(", len(SENTENCE), "characters )")


if __name__ == "__main__":
    main()
