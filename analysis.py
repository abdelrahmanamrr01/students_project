import pandas as pd
import matplotlib.pyplot as plt

# read the data
df = pd.read_csv("student_results.csv")

print("Number of students:", len(df))
print("Average final grade:", round(df["final_grade"].mean(), 1))
print()

# average grade per major
print("Average grade per major:")
print(df.groupby("major")["final_grade"].mean().round(1))
print()

# which columns affect the final grade the most
print("Correlation with final grade:")
print(df.drop(columns=["student_id"]).corr(numeric_only=True)["final_grade"].round(2))

# chart 1: study hours vs final grade
plt.figure(figsize=(7, 5))
plt.scatter(df["study_hours_per_week"], df["final_grade"], alpha=0.6)
plt.title("Study Hours vs Final Grade")
plt.xlabel("Study hours per week")
plt.ylabel("Final grade")
plt.savefig("study_vs_grade.png", dpi=150, bbox_inches="tight")
plt.close()

# chart 2: average grade per major
plt.figure(figsize=(7, 5))
df.groupby("major")["final_grade"].mean().plot(kind="bar")
plt.title("Average Final Grade per Major")
plt.xlabel("Major")
plt.ylabel("Average grade")
plt.xticks(rotation=0)
plt.savefig("grade_per_major.png", dpi=150, bbox_inches="tight")
plt.close()

print()
print("Charts saved: study_vs_grade.png, grade_per_major.png")
