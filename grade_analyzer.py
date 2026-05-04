
scores = [88, 45, 92, 67, 73, 95, 81, 56, 78, 100, 62, 85, 90, 38, 71]

print("=" * 30)
print("------- Grade Analyzer -------")
print("=" * 30)

total = len(scores)
print(f"Total scores: {total}")

average = sum(scores) / len(scores)
print(f"Average score: {average:.1f}")

highest = max(scores)
lowest = min(scores)
print(f"Highest score: {highest}")
print(f"Lowest score: {lowest}")

passing = 0
failing = 0

for score in scores:
    if score >= 60:
        passing += 1
    else:
        failing += 1


print(f"Passing (60+): {passing}")
print(f"Failing (below 60): {failing}")

print("\n------- Grade Distribution -------")
grade_counts = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}

for score in scores:
    if score >= 90:
        grade_counts["A"] += 1
    elif score >= 80:
        grade_counts["B"] += 1
    elif score >= 70:
        grade_counts["C"] += 1
    elif score >= 60:
        grade_counts["D"] += 1
    else:
        grade_counts["F"] += 1

for grade, count in grade_counts.items():
    print(f"{grade}: {count} students")

print("\n------- Add More Scores -------")

while True:
    user_input = input("Enter a new score (or type 'done' to stop): ")

    if user_input.lower() == "done":
        print("Exiting.")
        break

    try:
        score = int(user_input)
    except ValueError:
        print("Invalid input.")
        continue

    scores.append(score)
    average = sum(scores) / len(scores)
    print(f"Final Average: {average:.1f}")
