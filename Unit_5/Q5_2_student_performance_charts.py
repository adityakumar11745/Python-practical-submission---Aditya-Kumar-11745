# Name       : Aditya Kumar
# Roll No    : ERP : RU-25-11745
# Unit       : 5 - Data Manipulation & Visualization (Pandas & Matplotlib)
# Question   : 5.2 - Multi-Chart Student Performance Report
import matplotlib
matplotlib.use("Agg")                       # works without a display; remove to use plt.show()
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

np.random.seed(42)
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]
n = 24
df = pd.DataFrame(np.random.randint(35, 100, size=(n, 5)), columns=subjects)
df.insert(0, "Student", [f"Student_{i:02d}" for i in range(1, n + 1)])

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (5 * 100) * 100


def grade(p):
    return "A" if p >= 80 else "B" if p >= 70 else "C" if p >= 60 else "D" if p >= 50 else "F"


df["Grade"] = df["Percentage"].apply(grade)
avg = df[subjects].mean()
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).dropna()

print(df.head(10).to_string(index=False))
print("\nSubject averages:\n", avg.round(2))
print("\nGrade distribution:\n", grade_counts)
df.to_csv("student_results.csv", index=False)

# (a) Bar chart
colors = ["#3498db", "#e74c3c", "#2ecc71", "#f39c12", "#9b59b6"]
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(avg.index, avg.values, color=colors, edgecolor="black", label="Average marks")
for b in bars:
    ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.8, f"{b.get_height():.1f}", ha="center", fontweight="bold")
ax.set_title("Average Marks per Subject", fontsize=14, fontweight="bold")
ax.set_xlabel("Subject")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", linestyle="--", alpha=0.6)
ax.legend()
fig.tight_layout()
fig.savefig("bar_subject_averages.png", dpi=300)
plt.close(fig)

# (b) Pie chart with exploded top slice
fig, ax = plt.subplots(figsize=(7, 7))
explode = [0.1 if g == grade_counts.idxmax() else 0 for g in grade_counts.index]
wedges, _, _ = ax.pie(grade_counts.values, labels=grade_counts.index, explode=explode, autopct="%1.1f%%",
                      startangle=90, shadow=True,
                      colors=["#2ecc71", "#3498db", "#f1c40f", "#e67e22", "#e74c3c"][:len(grade_counts)])
ax.set_title("Grade Distribution (%)", fontsize=14, fontweight="bold")
ax.legend(wedges, [f"Grade {g}" for g in grade_counts.index], title="Grades", loc="center left", bbox_to_anchor=(1, 0.5))
fig.tight_layout()
fig.savefig("pie_grade_distribution.png", dpi=300)
plt.close(fig)

# (c) Histogram of percentages
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#1abc9c", edgecolor="black", label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--", label=f"Mean = {df['Percentage'].mean():.1f}%")
ax.set_title("Distribution of Overall Percentages", fontsize=14, fontweight="bold")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(True, linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig("hist_percentage_distribution.png", dpi=300)
plt.close(fig)

print("\nSaved: bar_subject_averages.png, pie_grade_distribution.png, hist_percentage_distribution.png")
