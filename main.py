"""Build the single noodle review line for this competition.

The pack speaks as a Yelp reviewer: a star rating folded into the
complaint, the specific night (third packet this week, boiled at
2am in an unwashed mug, assignment due at nine untouched), and a
turn at the end instead of a plain whine. The noodle gave flavour;
the eater gave it insomnia, so the review lands on the eater, not
on the noodles. One star, honestly earned.
"""

from pathlib import Path
MAX_CHARS = 199

REVIEW_LINE = "1 star: third packet this week, boiled at 2am in an unwashed mug while the assignment due at nine sits untouched. I gave you flavour; you gave me insomnia."

def build_line():
    """Return the review line, checked against the kit gate."""
    line = REVIEW_LINE
    if not 1 <= len(line) <= MAX_CHARS or line != line.strip() or "\n" in line:
        raise ValueError("review line must be one trimmed line of 1-199 characters")
    if line != " ".join(line.split()):
        raise ValueError("review line must use single spaces between words")
    if "1 star" not in line or "third packet" not in line or "2am" not in line:
        raise ValueError("review line must carry the star rating, the packet count and the hour")
    return line

def main():
    """Write the validated review line to /output/entry.txt."""
    line = build_line()
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line, encoding="utf-8")
    print(line)

if __name__ == "__main__":
    main()
