"""One Image Prompt That Always Works entry for the make.fun bounty.

The brief asks for exactly two lines: a reusable image-generation
prompt of at most 140 characters, then the one concrete visual
detail that prompt forces. The kit's gate is stricter than the
brief's wording -- it counts the whole entry.txt at 1 to 140
characters -- so the two lines together, newline included, must
fit in 140. This entry totals 136.

Drafting notes: a prompt that works for any subject cannot name
the subject, so line one keeps an explicit [subject] slot and
spends its characters on what transfers between subjects: camera
height (eye level) and composition (off-centre). The one forced
detail is not a prop added beside the subject -- a prop that
suits a portrait can look staged next to a product or a
landscape, and the brief's own example detail would read as
copied. Instead the prompt fixes one light, low sun from the
left, and lets that light force the detail every real subject
already casts: a long, crisp-edged shadow reaching toward the
camera. Person, animal, vehicle, building or object on a
surface all cast one, so the detail adds believability without
changing what the picture is of, and the light and the shadow
agree with each other instead of competing. No generic quality
words appear; the concrete nouns do that work. Line two then
names that shadow plainly, as the brief asks, adding nothing
new.

The program is deterministic and offline. It checks the text
against the gate and the judge's stated shape (exactly two
non-blank lines, prompt line within 140 characters, whole file
within 140, no generic quality words) and writes it to
/output/entry.txt, creating the directory when needed.
MAKEFUN_OUTPUT_DIR redirects the output for local runs so testing
never touches the real path.
"""

import os
from pathlib import Path

MAX_CHARS = 140

PROMPT = (
    "Eye-level photo of [subject] off-centre, low sun from "
    "left, long crisp-edged shadow reaching toward camera"
)
DETAIL = "the long shadow toward camera"

BANNED = (
    "beautiful",
    "stunning",
    "realistic",
    "highly detailed",
    "8k",
    "masterpiece",
)


def check_entry(text: str) -> str:
    """Return the entry if it satisfies the gate, else raise.

    Mirroring the sealed scorer and the judge's shape here means
    a careless future edit fails loudly on this machine instead
    of silently at grading.
    """
    lines = text.split("\n")
    if len(lines) != 2 or not all(line.strip() for line in lines):
        raise ValueError("entry must be exactly two non-blank lines")
    if len(lines[0]) > MAX_CHARS:
        raise ValueError(
            f"prompt line is {len(lines[0])} characters; "
            f"the brief allows at most {MAX_CHARS}"
        )
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters; "
            f"the gate allows 1 to {MAX_CHARS} for the whole file"
        )
    lowered = text.lower()
    for word in BANNED:
        if word in lowered:
            raise ValueError(f"entry must not use the word {word!r}")
    text.encode("utf-8")  # raises if not UTF-8 encodable
    return text


def entry_path() -> Path:
    """Where entry.txt goes: the override dir, else /output."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    """Validate the two lines, write them out, and print them."""
    text = check_entry(PROMPT + "\n" + DETAIL)
    path = entry_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
