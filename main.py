"""Good Girl inspired kitchen perfumery recipe.

Writes one beginner-friendly perfume recipe to /output/entry.txt.
Only the public Good Girl notes are used: almond, coffee, tuberose,
jasmine sambac, tonka bean, cacao, and vanilla.
"""

import os

RECIPE = """Good Girl Inspired Kitchen Perfumery (50 g batch, 20% concentrate)
Use ready-made fragrance oils/absolutes; follow each supplier's safe-use limit. Perfumer's alcohol is only the carrier, not a scent note.

Concentrate, 10.0 g total:
Tuberose 2.2 g
Jasmine sambac 1.8 g
Coffee 1.2 g
Cacao 1.0 g
Almond 1.2 g
Tonka bean 1.3 g
Vanilla 1.3 g
Carrier: perfumer's alcohol 40.0 g

Bright tuberose and jasmine sambac lead as the floral heart. Coffee and cacao sit in the warm middle. Almond, tonka bean, and vanilla form the sweet, lasting base.

Method: Put a clean glass bottle on a kitchen scale and tare it. Weigh in each note, then add the alcohol. Cap tightly and shake 1 minute. Store dark and cool. Shake daily for the first week, then cure and macerate 3-4 weeks before use. Shake again before spraying.

Safety: Patch test on inner elbow, wait 24 hours, stop if itching or redness. Keep from flame, eyes, and children. Do not drink.
"""


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip(), "recipe must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
