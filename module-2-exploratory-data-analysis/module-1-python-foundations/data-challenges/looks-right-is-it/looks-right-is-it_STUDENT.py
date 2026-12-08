#!/usr/bin/env python3
"""Looks Right. Is It?: see DataChallengeOverview&Steps.md for the steps."""

DATA_FILE = "timesheet_hours.csv"  # edit the filepath with the data

with open(DATA_FILE) as f:
    lines = f.read().splitlines()


# ===== Day 1 =====

# Step 1: Follow the TypeError in `weekly_hours()` Back to Its Cause

def add_hours(total, hours):
    return total + hours


def weekly_hours(lines, emp_id):
    total = 0
    for row in lines[1:]:
        parts = row.split(",")
        if parts[0] == emp_id:
            total = add_hours(total, int(parts[3]))
    return total


print("Rosa Alvarez, weekly hours:", weekly_hours(lines, "E101"))

# Step 1, answer 1:
# TypeError: total is an int, hours was a string. int + str don't add.
# Step 1, answer 2:
# parts[2] is the day column, not hours. Hours is parts[3].
# Step 1, answer 3:
# The fix is parts[3] wrapped in int(), so add_hours gets a number.


# Step 2: Trace the ZeroDivisionError Back to the Hand-Typed Staff List

def days_worked(lines, emp_id):
    days = 0
    for row in lines[1:]:
        if row.split(",")[0] == emp_id:
            days = days + 1
    return days
staff = []
for row in lines[1:]:
    emp_id = row.split(",")[0]
    if emp_id not in staff:
        staff.append(emp_id)
print("employees in the file:", len(staff))
for emp_id in staff:
    hours = weekly_hours(lines, emp_id)
    days = days_worked(lines, emp_id)
    print(emp_id, "| hours:", hours, "| days:", days,
          "| average per day:", hours / days)

# Step 2, answer 1:
# It crashed on E106. E103 was the last one that printed.
# Step 2, answer 2:
# E106 ain't in the CSV, so days_worked gives 0, and hours / 0 is ZeroDivisionError.
# Step 2, answer 3:
# Don't hand-type the list. Build it from the file, one of each ID, and E104 shows up and E106 drops out.



# ===== Day 2 =====

# Step 3: Find Why Four of the Five Weekly Hour Totals Are Wrong

records = []
for row in lines[1:]:
    emp_id, name, day, hours, rate = row.split(",")
    records.append({"id": emp_id, "name": name, "day": day,
                    "hours": int(hours), "rate": float(rate)})

employee_ids = []
for r in records:
    if r["id"] not in employee_ids:
        employee_ids.append(r["id"])


for emp in employee_ids:
    total = 0
    name = ""
    for r in records:
        if r["id"] == emp:
            name = r["name"]
            total = total + r["hours"]
    print(emp, name, "| weekly hours:", total)

# Step 3, answer 1:
# total was set to 0 once, outside the loop, so every employee after the first kept the last person's hours added on.
# Step 3, answer 2:
# Move total = 0 inside the outer loop, so it resets for each employee.
# Step 3, answer 3:
# Only the first total was right. The other four were running totals, not weekly totals.




# Step 4: Fix Two Overtime Bugs That Overpay the Firm by $1,810 a Week

def weekly_pay(hours, rate):
    if hours > 40:
        return 40 * rate + (hours - 40) * rate * 1.5
    return hours * rate


owed_overtime = 0
payroll = 0.0
for emp in employee_ids:
    total = 0
    name = ""
    rate = 0.0
    for r in records:
        if r["id"] == emp:
            name = r["name"]
            rate = r["rate"]
            total = total + r["hours"]
    if total >= 40:
        owed_overtime = owed_overtime + 1
    pay = weekly_pay(total, rate)
    payroll = payroll + pay
    print(f"{name:16} {total:3} hrs  ${pay:>9,.2f}")

print("employees owed overtime:", owed_overtime)
print(f"TOTAL PAYROLL: ${payroll:,.2f}")

# Step 4, answer 1:
# Old code paid 1.5x on ALL hours once you hit 40. Handbook is 1.5x only on the hours OVER 40, first 40 at straight rate.
# Step 4, answer 2:
# >= 40 counts 40 exactly as overtime. It has to be > 40, in weekly_pay and in the owed_overtime count.
# Step 4, answer 3:
# At exactly 40 hours, pay is 40 * rate, no overtime. Over 40, pay is 40 * rate + (hours - 40) * rate * 1.5.

