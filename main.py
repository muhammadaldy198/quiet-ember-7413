"""make.fun program/v1 entry: one regretted line said out loud in a room."""
from pathlib import Path

# Gate (RULES verbatim): one line, 1-140 chars, quoted speech, at most one
# context sentence before it. No exactly-four-words gate in sealed scorer.
# Revised after cold read: dropped written ‘staring/I said’ narration from upgrade B.
LINE = 'Four interviewers stared when they asked why I\'d left: "Promoted— sorry, fired, fired."'


def main() -> None:
    # ponytail: static line, deterministic by construction; add input handling only if a future kit gates on data
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)  # sandbox may not pre-create /output
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
