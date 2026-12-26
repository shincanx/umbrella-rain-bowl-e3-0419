"""Umbrella excuse, entry three, rebuilt fresh in a new directory.

The angle I chose is the inverted canopy as a rain bowl: the umbrella
insists it did not fail, it merely turned upward to collect water for
the fern stranded in a cracked sidewalk planter. That gives the excuse
a shameless little act of charity, a specific street-side plant, and a
final comparison that makes the soaked owner sound like the selfish
one for complaining. I considered blaming the gust, calling the flip
a cup, and claiming the puddle had already ruined the owner's shoes,
but the thirsty fern version keeps the premise almost reasonable for
half a second before the punchline lands.
"""

import os
from pathlib import Path


SENTENCE = (
    "I didn't flip, I became a rain bowl: the fern in the cracked "
    "sidewalk planter looked thirstier than you looked dry."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
