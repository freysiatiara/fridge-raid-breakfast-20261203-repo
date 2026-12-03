"""Fridge Raid Breakfast entry: writes one complete recipe to entry.txt.

Stdlib only. Output path: ENTRY_OUTPUT, else OUTPUT_DIR /
MAKEFUN_OUTPUT_DIR + 'entry.txt', else '/output/entry.txt'.
"""

import os

ENTRY = """Golden Oat-Crunch Breakfast Stack
Serves 1 - about 10 minutes - about 32g protein

Ingredients: 2 eggs, 40g oats, 3 tbsp Greek yogurt, 1 slice bread, 30g cheese, 1 tsp butter, salt, pepper, chilli flakes.

1. Whisk 1 egg, the oats, the yogurt and a pinch of salt into a thick batter; rest 1 minute.
2. Melt the butter in a pan over medium heat. Spoon in the batter and flatten into a small pancake. Fry 2 minutes until golden and crisp underneath.
3. Flip the pancake, scatter the cheese on top, and crack the second egg beside it. Fry 2-3 minutes until the egg white sets and the cheese melts.
4. Toast the bread in the same pan. Slide the oat pancake onto the toast, top with the fried egg, and finish with pepper and chilli flakes.
"""


def main():
    out = os.environ.get("ENTRY_OUTPUT")
    if not out:
        base = os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR")
        out = os.path.join(base, "entry.txt") if base else "/output/entry.txt"
    text = ENTRY
    assert 1 <= len(text) <= 1000, "entry length out of gate range"
    assert text.strip(), "entry must not be only whitespace"
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(out, 0o644)
    # Read-back verification: the written file must match the intended
    # entry byte-for-byte and carry mode 0644.
    with open(out, "rb") as f:
        written = f.read()
    assert written == text.encode("utf-8"), "entry.txt read-back mismatch"
    assert (os.stat(out).st_mode & 0o777) == 0o644, "entry.txt mode is not 0644"


if __name__ == "__main__":
    main()
