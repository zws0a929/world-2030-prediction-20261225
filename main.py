"""Funniest One-Line World Prediction for 2030.

Draft v1 (rejected): toothbrush/fridge snitching to dentist/doctor.
Repetitive verb, weak ending, and appliance surveillance is a common take.

Draft v2:
In 2030, first dates will begin with your AI assistants swapping red
flags, leaving the humans free to just order dessert.

Notes: dating is everyday life, agent-to-agent screening already feels
close, and the dessert twist gives it a quotable landing. Still needs
tightening: "your AI assistants" is slightly ambiguous, and "just"
may be doing useful comic work or may be filler.

Final: push v2 one step further -- the assistant does not just screen,
it goes on the dates, and the human is only woken for promising
dessert. That is eerier, lazier, and more quotable than v2 while
staying a single everyday-life prediction well under 180 characters.
"""

import os

PREDICTION = (
    "In 2030, your AI assistant will go on your first dates, swap red "
    "flags with theirs, and only wake you if dessert looks promising."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PREDICTION + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
