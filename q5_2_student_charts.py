# Name: Aakriti Singh | Roll No: RU-25-10007 | Unit: 5 | Question: 5.2
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]
df = pd.DataFrame(rng.integers(30, 100, size=(25, 5)), columns=subjects)
df.insert(0, "Student", [f"S{i+1:02d}" for i in range(25)])

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100

def grade(p):
    return "A" if p >= 85 else "B" if p >= 70 else "C" if p >= 55 else "D" if p >= 40 else "F"
df["Grade"] = df["Percentage"].apply(grade)

avg = df[subjects].mean()
print(avg.round(2)); print(df["Grade"].value_counts())

# (a) Bar chart
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(subjects, avg.values, color=["#3498db", "#e67e22", "#2ecc71", "#9b59b6", "#e74c3c"], label="Average marks")
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.set(title="Average Marks per Subject", xlabel="Subject", ylabel="Average marks", ylim=(0, 100))
ax.grid(axis="y", linestyle="--", alpha=0.6); ax.legend()
fig.savefig("bar_chart.png", dpi=300, bbox_inches="tight"); plt.close(fig)

# (b) Pie chart
gc = df["Grade"].value_counts()
explode = [0.12 if g == gc.idxmax() else 0 for g in gc.index]
fig, ax = plt.subplots(figsize=(6, 6))
ax.pie(gc.values, labels=gc.index, autopct="%1.1f%%", explode=explode, shadow=True, startangle=90)
ax.set_title("Grade Distribution"); ax.legend(gc.index, title="Grade", loc="best")
fig.savefig("pie_chart.png", dpi=300, bbox_inches="tight"); plt.close(fig)

# (c) Histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#1abc9c", edgecolor="black", label="Students")
ax.set(title="Distribution of Overall Percentages", xlabel="Percentage", ylabel="Number of students")
ax.grid(linestyle="--", alpha=0.6); ax.legend()
fig.savefig("histogram.png", dpi=300, bbox_inches="tight"); plt.close(fig)
print("Saved bar_chart.png, pie_chart.png, histogram.png")
