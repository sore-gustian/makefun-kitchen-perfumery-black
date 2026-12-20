"""Nadia's Closet Dessert.

An inspired-by Black Opium recipe built only from its publicly
known notes: black coffee and vanilla up front, jasmine and orange
blossom in the middle, pear and pink pepper for lift, patchouli
and cedar underneath. Every ingredient is weighed in whole grams
for a 100 g batch so an ordinary kitchen scale can handle it, the
strong absolutes are used as 10% dilutions for a beginner, and
the method ends with maceration, resting, and a patch test.
Revision: a short wear note now tells the beginner what order
the notes should arrive in, so the recipe can be checked against
the real scent arc instead of judged on ingredients alone.
"""

import os

ENTRY = """Nadia's Inspired-By Black Opium (100 g batch)
Weigh: 82 g perfumer's alcohol, 5 g vanilla absolute (10% dilution), 4 g coffee CO2 extract, 2 g jasmine absolute (10%), 2 g orange-blossom absolute (10%), 2 g pear accord, 1 g pink-pepper CO2, 1 g patchouli oil, 1 g cedarwood oil.
1) Pour the alcohol into a clean glass bottle; add vanilla and coffee and swirl.
2) Add jasmine, orange blossom, pear, pink pepper, patchouli and cedar; cap and shake 30 seconds.
3) Macerate in a dark, cool place 14 days, shaking daily; rest 7 more days, then filter if cloudy.
Wear note: coffee and vanilla first, white flowers and pear next, patchouli and cedar last.
Patch test first: dab the finished perfume inside your elbow, wait 24 hours, and stop if it itches or reddens. Flammable: keep from flame and eyes, and never apply the undiluted oils to skin. Your closet will smell like dessert; charge it rent."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, "the brief caps the recipe at 1000 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
