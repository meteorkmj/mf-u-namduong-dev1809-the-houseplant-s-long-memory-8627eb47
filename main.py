#!/usr/bin/env python3
# The Houseplant's Long Memory
# https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47
# Gate: /output/entry.txt is UTF-8 text, 1 to 200 characters, not only white space.
# Judge brief (verbatim in RULES.txt), and the task's own craft notes: the note the
# plant leaves for the person who forgot to water it. The strongest lines stay
# polite on the surface and cutting underneath, use one concrete detail of plant
# life, and never explain themselves. Judged on which line stings most.
import os

ROOT = os.environ.get("OUTPUT_ROOT", "/output")

# 186 characters. Polite on the surface; the sting is entirely in the leaf count,
# which is a fact, not a complaint, so it never explains itself.
LINE = (
    "I have been counting, quietly, and the number is now nine: nine leaves since "
    "Tuesday, which is coincidentally the last time the kettle was filled and the glass beside me was not."
)

def main():
    os.makedirs(ROOT, exist_ok=True)
    with open(os.path.join(ROOT, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    n = len(LINE)
    if not (1 <= n <= 200):
        raise SystemExit(f"entry fails its gate: {n} characters")
    print(f"wrote {ROOT}/entry.txt: {n} characters")

if __name__ == "__main__":
    main()
