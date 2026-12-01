#!/usr/bin/env python3
"""Lab: Stress-Test Your Code: Timing & Efficiency
GitBook Quest 1.9: Lookups Matter

HOW TO RUN
    Open a terminal in this file's folder and run:
        python3 stress-test-timing-practice_STUDENT.py
    Or make it executable once:
        chmod +x stress-test-timing-practice_STUDENT.py
    and from then on run it directly:
        ./stress-test-timing-practice_STUDENT.py
    The first line, #!/usr/bin/env python3 (the "shebang"), is what
    makes ./ work. python3 <file> ignores it as a comment.

ANSWER EVERYTHING IN THIS FILE
    - Code goes under each step's banner.
    - Written answers go in # comments under each "# Your answer:"
      line.
    - Run the file after every change. It runs top to bottom, so a
      later step can use anything an earlier step made.

HINTS live in the worksheet (LiveLabOverview&Steps.md), collapsed
under each step. Open one only when you are stuck.

SUBMIT
    Commit this file (you may rename it stress-test-timing-practice.py) to your own data
    challenge repo, inside your Module 1 folder. Paste its direct GitHub URL
    into the LMS.
"""

# ===== Step 1: Generate Batches of Your Class at Three Sizes (10, 1,000, and 100,000) =====
# Any class works: your own from Day 15's lab, a new one, or the sample
# LibraryTool on today's slides.

import random  # Python's built-in module for random values

# TODO: paste your class here (or the sample LibraryTool from the slides)

class LibraryTool:
    def __init__(self, tool_name, quantity_available, requires_inspection):
        self.tool_name = tool_name
        self.quantity_available = quantity_available
        self.requires_inspection = requires_inspection

    def is_available(self):
        return self.quantity_available > 0


def make_batch(size):
    batch = []
    for i in range(size):
        tool = LibraryTool(
            tool_name=f"Tool{i}",
            quantity_available=random.randint(0, 5),
            requires_inspection=random.choice([True, False])
        )
        batch.append(tool)
    return batch


small_batch = make_batch(10)
medium_batch = make_batch(1000)
large_batch = make_batch(100000)
print(len(small_batch), len(medium_batch), len(large_batch))

# ===== Step 2: Write Two Searches Over That Batch - a Linear Scan and a Dict Lookup - and Confirm They Agree =====
# Same two functions Day 16's lecture wrote over SupplyItem - now over your
# own class and a much bigger batch.

def find_by_name_linear(tools, name):
    for tool in tools:
        if tool.tool_name == name:
            return tool
    return None


def build_lookup(tools):
    return {tool.tool_name: tool for tool in tools}


lookup = build_lookup(large_batch)
lookup_name = "Tool99999"
print(find_by_name_linear(large_batch, lookup_name))
print(lookup.get(lookup_name))
print(find_by_name_linear(large_batch, lookup_name) is lookup.get(lookup_name))

# ===== Step 3: Put a Stopwatch on Both Searches at All Three Sizes and Record the Numbers =====
# Predict the pattern before running: which column should grow as size
# grows, and which should stay roughly flat?
# linear_time should grow with input size because it is O(n), while dict_time should stay roughly flat because dictionary lookup is average-case O(1).



import time  # Python's built-in module; time.perf_counter() is new

# Prediction:
# linear_time should grow with input size because it is O(n), while dict_time should stay roughly flat because dictionary lookup is average-case O(1).

pairs = [
    (len(small_batch), small_batch),
    (len(medium_batch), medium_batch),
    (len(large_batch), large_batch),
]

# TODO: loop over that list: for size, batch in pairs:
for size, batch in pairs:
    target = f"Tool{size - 1}"  # last tool, worst case for linear
    lookup_for_batch = build_lookup(batch)

    start = time.perf_counter()
    found_linear = find_by_name_linear(batch, target)
    linear_time = time.perf_counter() - start

    start = time.perf_counter()
    found_dict = lookup_for_batch.get(target)
    dict_time = time.perf_counter() - start

    print(size, linear_time, dict_time)
    print("  agree:", found_linear is found_dict)


 #earch for "NotThere" on purpose: a missing name is the worst case
# 10 6.25033862888813e-07 3.3300602808594704e-07
 # agree: True
#1000 1.0666029993444681e-05 6.249756552278996e-07
  #agree: True
#100000 0.0006845410098321736 3.7497375160455704e-07



# Missing name: worst case for both, linear has to check everything
    start = time.perf_counter()
    find_by_name_linear(batch, "NotThere")
    linear_miss = time.perf_counter() - start

    start = time.perf_counter()
    lookup_for_batch.get("NotThere")
    dict_miss = time.perf_counter() - start

    print(size, "miss:", linear_miss, dict_miss)
# ===== Step 4: Answer Your Manager's Question in One Sentence, in Big-O Terms =====

# Your answer:
# Linear scan is O(n) so it gets slower as the batch grows, dict lookup is O(1) so it stays flat once the dict is built.
#

# ===== Step 5: Optional Stretch: Ask an AI How to Speed Up Your Linear Scan, Then Make It Prove It =====
# Stretch work only - beyond the core lab budget. Take it if you finish
# Steps 1-4 early. Same 'verify before trusting' habit from Module 0's
# AI-literacy lesson, now applied to a code-optimization claim instead of a
# chatbot fact claim.

# Your answer:
# AI would say sort it and binary search it or build a dict, but binary search is still O(log n) and needs a sorted list, the dict is already O(1) so the real fix is don't linear scan when you search by name a lot, build the lookup once and reuse it.
#

# ----- Share Out -----
# Last 15 minutes, back together as a class. Bring:
#
# Bring your numbers, not a summary of them. Specifically:
# - Your timings at each batch size, for both searches. Everyone tested a
#   different class on a different laptop, so the raw numbers won't match -
#   put yours up anyway.
# - Which column changed as the batch grew, and which one didn't. - The
#   batch size where the difference stopped being something you had to
#   squint at.
# - Whether anything surprised you. A linear scan that looked suspiciously
#   flat is worth raising - say what you found out was going on.
# - If you tried the AI stretch: what it claimed, and whether your own
#   timings actually backed it up. "It was wrong" is a good answer if you
#   can show the number that proves it.
#
# Be ready for "why does that happen?" - the timings are evidence, and the
# explanation is what's being assessed.
#
# Be ready to answer "why did you do it that way?"

# Your notes for the share out:
#
#
