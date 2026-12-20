# Name: Yash Kumar Nirmalkar
# Roll Number (ERP): RU-25-11628
# Section: B
# Unit: 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question: 5.2 - Multi-Chart Student Performance Report

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")                    # save files without needing a display
import matplotlib.pyplot as plt

rng = np.random.default_rng(11)
subjects = ["Maths", "Physics", "Chemistry", "English", "CS"]
n = 24
df = pd.DataFrame(
    np.clip(rng.normal(66, 24, (n, 5)), 25, 100).round().astype(int),
    columns=subjects,
)
df.insert(0, "Student", [f"Student_{i:02d}" for i in range(1, n + 1)])
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100


def grade(p):
    if p >= 80: return "A"
    if p >= 65: return "B"
    if p >= 50: return "C"
    if p >= 40: return "D"
    return "F"


df["Grade"] = df["Percentage"].apply(grade)
df.to_csv("students_data.csv", index=False)

averages = df[subjects].mean().round(2)
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).dropna().astype(int)
print(df.head(10).to_string(index=False))
print("\nSubject averages:\n", averages)
print("\nGrade distribution:\n", grade_counts)

# (a) Bar chart
fig, ax = plt.subplots(figsize=(8, 5))
colors = ["#4C72B0", "#DD8452", "#55A868", "#C44E52", "#8172B3"]
bars = ax.bar(averages.index, averages.values, color=colors, edgecolor="black", label="Average marks")
for b, v in zip(bars, averages.values):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.8, f"{v:.1f}", ha="center", fontweight="bold")
ax.set_title("Average Marks per Subject", fontsize=14, fontweight="bold")
ax.set_xlabel("Subject")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", linestyle="--", alpha=0.6)
ax.legend()
fig.tight_layout()
fig.savefig("bar_chart.png", dpi=300)
plt.close(fig)

# (b) Pie chart with exploded top slice
fig, ax = plt.subplots(figsize=(6.5, 6.5))
explode = [0.12 if i == 0 else 0 for i in range(len(grade_counts))]
wedges, texts, autotexts = ax.pie(
    grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%", explode=explode,
    startangle=90, shadow=True,
    colors=["#55A868", "#4C72B0", "#F0C75E", "#DD8452", "#C44E52"][:len(grade_counts)])
ax.legend(wedges, [f"Grade {g}" for g in grade_counts.index], title="Grades", loc="lower right")
ax.set_title("Grade Distribution (%)", fontsize=14, fontweight="bold")
fig.tight_layout()
fig.savefig("pie_chart.png", dpi=300)
plt.close(fig)

# (c) Histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#4C72B0", edgecolor="black", alpha=0.85,
        label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--",
           label=f"Mean = {df['Percentage'].mean():.1f}%")
ax.set_title("Distribution of Overall Percentages", fontsize=14, fontweight="bold")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(linestyle="--", alpha=0.6)
ax.legend()
fig.tight_layout()
fig.savefig("histogram.png", dpi=300)
plt.close(fig)

print("\nSaved: bar_chart.png, pie_chart.png, histogram.png, students_data.csv")
