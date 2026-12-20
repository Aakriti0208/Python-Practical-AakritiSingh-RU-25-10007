# Name: Aakriti Singh | Roll No: RU-25-10007 | Unit: 1 | Question: 1.3
def grade(p):
    if p >= 90: return "A"
    if p >= 75: return "B"
    if p >= 60: return "C"
    if p >= 40: return "D"
    return "F"

n = int(input("Number of students: "))
records = []
for i in range(n):
    roll = int(input(f"\nStudent {i+1} roll no: "))
    name = input("Name: ")
    marks = tuple(float(input(f"  Marks in subject {j+1} (out of 100): ")) for j in range(4))
    records.append((roll, name, marks))
students = tuple(records)          # nested tuple of tuples

results = []
for roll, name, (m1, m2, m3, m4) in students:      # tuple unpacking
    total = m1 + m2 + m3 + m4
    pct = total / 4
    results.append((roll, name, (m1, m2, m3, m4), total, pct, grade(pct)))
results = tuple(results)

print("\n{:<6}{:<15}{:>8}{:>8}{:>7}".format("Roll", "Name", "Total", "%", "Grade"))
print("-" * 44)
for roll, name, _, total, pct, g in results:
    print(f"{roll:<6}{name:<15}{total:>8.1f}{pct:>8.2f}{g:>7}")

topper = max(results, key=lambda r: r[4])
lowest = min(results, key=lambda r: r[4])
print(f"\nTopper : {topper[1]} ({topper[4]:.2f}%)")
print(f"Lowest : {lowest[1]} ({lowest[4]:.2f}%)")

subject_marks = list(zip(*(r[2] for r in results)))
for i, col in enumerate(subject_marks, 1):
    print(f"Subject {i} average: {sum(col)/len(col):.2f}")

pass_all = sum(all(m >= 40 for m in r[2]) for r in results)
print("Students passing all subjects:", pass_all)

ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[4], reverse=True))
print("Rank list:", ranked)
