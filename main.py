# SPDX-License-Identifier: MIT
import os

# Golden One-Forty Decigram: 140g, 25.2g fragrance + 114.8g alcohol.
# Vanilla heaviest 4.2g, bergamot smallest 0.3g. Checkpoints 10.0/21.3/25.2.
RECIPE = (
    "Golden One-Forty Decigram, a J'adore-inspired perfume for "
    "one 140g bottle, cosmetic-grade oils only, never food "
    "extracts. Weigh on a 0.1g scale into 114.8g perfumer's "
    "alcohol, base first: vanilla 4.2g, musk 2.8g, cedar 1.8g, "
    "blackberry 1.2g; scale checkpoint 10.0g, reweigh if it "
    "misses. Heart next: jasmine 3.1g, rose 2.5g, "
    "lily-of-the-valley 1.5g, tuberose 1.1g, freesia 1.0g, plum "
    "0.9g, orchid 0.7g, violet 0.5g; checkpoint 21.3g. Top last: "
    "pear 1.1g, magnolia 0.8g, melon 0.7g, peach 0.6g, mandarin "
    "0.4g, bergamot 0.3g, smallest because it shouts; checkpoint "
    "25.2g fragrance. If any supplier IFRA limit is lower, cut "
    "that note to the limit and top up with alcohol. Cap, shake "
    "daily the first week, cure cool and dark 28 days; paper-test "
    "day 7 and 21, pear first, jasmine-rose heart, vanilla-musk "
    "trail. Patch test one spray on your inner forearm, wait 24 "
    "hours, wash off if it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
