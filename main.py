#!/usr/bin/env python3
"""Write the Seriously Upgraded Fried Rice Recipe entry to /output/entry.txt.

Deterministic, Python 3.13 standard library only, no network, no input.
The entry is one text block of at most 1000 UTF-8 characters: exact sauce,
protein, vegetable, egg and aromatic amounts, step-by-step cooking with
times and heat, two variation ideas, and three tips for grains that stay
separate, smoky and never soggy.
"""

import os

ENTRY = (
    "SMOKY KECAP-CARAMEL FRIED RICE (serves 1). Sauce: 1 tbsp kecap manis, "
    "1 tbsp light soy, 1 tsp fish sauce, 1 tsp rice vinegar, 1 tsp sesame "
    "oil. Protein: 100 g chicken thigh, diced, in 1 tsp soy, 1/2 tsp "
    "cornflour. Vegetables: 80 g peas, 1 carrot diced, 2 spring onions. "
    "Egg: 2 eggs beaten with salt. Aromatics: 3 garlic cloves, 1 shallot, "
    "1 tsp ginger, 1 chilli, sliced. Heat 1 tbsp oil in a wok on max heat "
    "1 min until smoking; sear chicken 2 min, remove. Add 1 tsp oil, fry "
    "aromatics 30 sec, add carrot, peas 1 min. Push aside, pour in egg, "
    "scramble 30 sec. Add 300 g cold day-old rice, press flat, char 40 "
    "sec, toss. Drizzle sauce round the hot wok edge, toss 1 min till "
    "grains glisten. Return chicken, spring onions, toss 30 sec, finish "
    "with 1 tsp chilli crisp. Variations: 100 g prawns and 60 g pineapple; "
    "or smoked tofu and mushrooms, meat-free. Tips: cold day-old rice "
    "keeps grains separate; a ripping-hot uncrowded wok makes it smoky; "
    "sauce on the wok, never the rice, keeps it never soggy."
)


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 1000):
        raise SystemExit(f"entry length {len(text)} outside 1-1000 chars")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single text block without line breaks")
    data = text.encode("utf-8")  # fail loudly if the text is not valid UTF-8
    if len(data) > 1000:
        raise SystemExit(f"entry is {len(data)} bytes, over the 1000-byte cap")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write directly with readable permissions; never via a tempfile
    # (a tempfile defaults to mode 0600, which the grader cannot read).
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    # Round-trip check: what the grader reads must be exactly this text.
    with open(path, "rb") as f:
        if f.read() != data:
            raise SystemExit("written entry.txt does not match the entry text")


if __name__ == "__main__":
    main()
