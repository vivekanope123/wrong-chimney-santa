"""Santa's excuse for the wrong gift, in one line.

Brief: one funny English line, Santa's own voice, clearly an
excuse for delivering the wrong gift; judged pairwise on laugh,
speed of the joke, Santa-ness and clean wording. Gate 1-200 chars.

Drafts were scored on those axes. The winner blames the one piece
of Santa infrastructure everyone knows -- Rudolph's nose -- lands
the wrong-gift image (doll mistaken for a dinosaur) in the same
breath, then closes on Santa's own defense: the doll roared when
squeezed. Two laughs, no setup, still Santa's voice throughout.
"""
import os
from pathlib import Path

# (laugh, santa-voice, speed, line)
DRAFTS = [
    (9, 9, 9, "Ho ho—oh no. Rudolph's nose died, I read the tag by "
              "sleigh-light, and your sister's doll looked exactly "
              "like a dinosaur. In my defense, it roared when I "
              "squeezed it."),
    (8, 8, 7, "Forgive me, little one — the elves labelled every box "
              "'definitely a pony', and I was three mince pies past "
              "checking."),
    (7, 9, 6, "Ho ho ho — sorry, kiddo: I read your list upside down, "
              "and the reindeer union says returns happen after cocoa."),
    (6, 7, 8, "The chimney was dark, the cookies were strong, and "
              "frankly, socks build character."),
]


def entry():
    return max(DRAFTS)[3]


if __name__ == "__main__":
    line = entry()
    assert "\n" not in line and 1 <= len(line) <= 200, len(line)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
