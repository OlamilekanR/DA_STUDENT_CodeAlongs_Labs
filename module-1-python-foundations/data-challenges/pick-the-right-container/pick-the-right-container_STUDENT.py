#!/usr/bin/env python3
"""Pick the Right Container: see DataChallengeOverview&Steps.md."""
import csv
import json
from pathlib import Path

DATA_FILE = "/Users/Marcy_Student/Documents/DA_STUDENT_CodeAlongs_Labs/module-1-python-foundations/data-challenges/data/station_taps.csv"  # edit the filepath with the data

with open(DATA_FILE,"r", encoding="utf-8") as f:
    rows = list(csv.reader(f))
header = rows[0]
taps = rows[1:]


# ===== Day 1 =====

# Step 1: Write `scan_for()` and Count Its Comparisons for Three Tap IDs
def scan_for(tap_id, records):
    comparisons = 0
    for row in records:
        comparisons +=1
        if row[0] == tap_id:
            return comparisons
    return comparisons


print("columns:", header)
print("rows in the log:", len(taps))
print("comparisons to find T001:", scan_for("T001", taps))
print("comparisons to find T040:", scan_for("T040", taps))
print("comparisons to find T999:", scan_for("T999", taps))

# Step 1, answer 1:
# matches return after scanning only a few rows, whereas a missing ID like T999 forces a full scan of every row in taps.
# Step 1, answer 2:
#Linear scan cost scales directly with where the match sits (or with len(taps) in the worst/missing case).




# Step 2: Print Scan Cost at 5 to 40 Rows, Then Count a Nested Pair Loop
for size in [5, 10, 20, 40]:
    worst = scan_for("T999", taps[:size])
    print("rows:", size, "| worst-case comparisons:", worst)
pairs = 0
for row1 in taps:
    for row2 in taps:
        pairs += 1
print("len(taps):", len(taps), "| pairs:", pairs)
big = len(taps) * 10
big_records = taps * 10
print(
    "big rows:",
    big,
    "| worst-case scan comparisons:",
    scan_for("T999", big_records),
    "| nested pair count:",
    big * big,
)# Step 2, answer 1:
#A single linear scan grows linearly (O(n)), while the nested pair loop grows quadratically (O(n^2)).

# Step 2, answer 2:
# Multiplying rows by 10 multiplies worst-case scan comparisons by 10, but multiplies pair loop iterations by 100.



# ===== Day 2 =====

# Step 3: Count Taps Per Card With Two Parallel Lists, and Their Comparisons
card_ids = []
tap_counts = []
comparisons = 0
for row in taps:
    card = row[1]
    found = False
for i in range(len(card_ids)):
    comparisons += 1
# TODO: if card_ids[i] == card, add 1 to tap_counts[i], set found, break
    if card_ids[i] == card:
        tap_counts[i] += 1
        found = True
    break
# TODO: after the inner loop, if not found, append `card` and 1 to the lists
if not found: 
        card_ids.append(card)
        tap_counts.append(1)

busiest = tap_counts.index(max(tap_counts))
print("distinct cards:", len(card_ids))
print("comparisons the two parallel lists needed:", comparisons)
print("busiest card:", card_ids[busiest], "with", max(tap_counts), "taps")

# Step 3, answer 1:
# Parallel lists require scanning through existing card_ids on each tap, accumulating many list comparisons.

# Step 3, answer 2:
#  Keeping two separate lists in sync by index is error-prone and slows down as distinct cards increase.



# Step 4: Count Taps Per Card With a Dictionary, and Stations With a Set
taps_by_card = {}
lookups = 0
for row in taps:
    card = row[1]
    lookups += 1
if card in taps_by_card:
    taps_by_card[card] += 1
else:
    taps_by_card[card] = 1
# TODO: assign `stations` to set(); loop over `taps` and .add() row[2]
stations = set()
for row in taps: 
    stations.add(row[2])
# TODO: assign `repeat_riders` to 0
repeat_riders = 0
for count in taps_by_card.values():
    if count > 1:
        repeat_riders += 1
print("distinct cards:", len(taps_by_card))
print("lookups the dictionary needed:", lookups)
print("unique stations:", len(stations), sorted(stations))
print("cards that tapped more than once:", repeat_riders)
print("taps for C001:", taps_by_card.get("C001", 0))


# Step 4, answer 1:
#A dict does direct key lookups instead of scanning a list of seen IDs each time, cutting lookup work dramatically.

# Step 4, answer 2:
# A set automatically deduplicates station names as each row is added without manual existence checks.

# Step 4, answer 3:
# Counting repeat riders is straightforward by checking which values in taps_by_card are greater than 1.

# Step 4, answer 4:
#Using .get("C001", 0) safely returns 0 if a card ID is absent instead of raising a KeyError.



# ===== Day 3 =====

# Step 5: Save the Summary as JSON and Read the TypeError a Set Causes
# TODO: replace each None with your Day 2 value; keep `stations` a set
summary = {
    "service_day": "2026-03-02",
    "total_taps": len(taps),
    "distinct_cards": len(taps_by_card),
    "stations": stations,
    "taps_by_card": taps_by_card,
}

print("about to serialize", len(summary), "keys")
text = json.dumps(summary, indent=2)
#print(text)

# Step 5, answer 1:
#
# Step 5, answer 2:
#
# Step 5, answer 3:
#


# Step 6: Write `tap_summary.json`, Reload It, and Check Which Types Survived

# TODO: assign summary["stations"] to a type JSON can hold; keep the key
summary["stations"] = list(stations)
# TODO: json.dump() `summary` into a with open("tap_summary.json", "w")
with open("tap_summary.json", "w") as f:
    json.dump(summary, f, indent=2)
with open("tap_summary.json", "r") as f:
    reloaded = json.load(f)

print("total_taps came back as:", reloaded["total_taps"])
print("taps_by_card came back as a", type(reloaded["taps_by_card"]).__name__)
print("C001 straight out of the file:", reloaded["taps_by_card"]["C001"])
print("stations came back as a", type(reloaded["stations"]).__name__)
print("round trip identical:", reloaded["taps_by_card"] == taps_by_card)

# Step 6, answer 1:
# ints, dicts, lists, strings, and numbers survived the round trip cleanly (though dict keys in JSON are always strings).

# Step 6, answer 2:
# stations came back as a list rather than a set because JSON does not preserve Python set types.
