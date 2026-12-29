import csv
from pathlib import Path

csv_path = Path(__file__).with_name("baseline_results.csv")

total = 0
correct = 0

with csv_path.open("r", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        total += 1
        if row["correct"].strip().upper() == "TRUE":
            correct += 1

score = (correct / total * 100) if total else 0

print(f"Total questions: {total}")
print(f"Correct answers: {correct}")
print(f"Incorrect answers: {total - correct}")
print(f"Baseline score: {score:.0f}% ({correct}/{total})")
