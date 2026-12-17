import csv

from detector import analyse

with open("test_messages.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

scams = caught = safe = false_alarms = 0

for row in rows:
    flagged = analyse(row["message"])["level"] != "Low"
    label = row["label"].strip().lower()
    if label == "scam":
        scams += 1
        caught += flagged
    elif label == "safe":
        safe += 1
        false_alarms += flagged
    if flagged != (label == "scam"):
        print("Wrong:", row["message"])

print(f"Scams caught: {caught} of {scams}")
print(f"Safe messages wrongly flagged: {false_alarms} of {safe}")
