
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# 1. LOAD STUDENT DATASET
# ==========================================

df = pd.read_csv("marks.csv")

print("\n========== STUDENT MARKS DATA ==========")
print(df)

print("\nTotal Students:", len(df))


# ==========================================
# 2. CALCULATE TOTAL AND AVERAGE
# ==========================================

subjects = ["maths", "python", "dbms", "networks"]

df["total"] = df[subjects].sum(axis=1)

df["average"] = df[subjects].mean(axis=1).round(2)

print("\n========== STUDENT TOTAL AND AVERAGE ==========")
print(df[["student", "total", "average"]])


# ==========================================
# 3. FIND TOPPER
# ==========================================

topper = df.loc[df["average"].idxmax()]

print("\n========== TOPPER ==========")
print("Topper Name:", topper["student"])
print("Average Marks:", topper["average"])


# ==========================================
# 4. FIND LOWEST SCORER
# ==========================================

lowest = df.loc[df["average"].idxmin()]

print("\n========== LOWEST SCORER ==========")
print("Student Name:", lowest["student"])
print("Average Marks:", lowest["average"])


# ==========================================
# 5. PASS AND FAIL ANALYSIS
# ==========================================

# A student passes if they score at least
# 40 marks in all four subjects.

df["result"] = df[subjects].ge(40).all(axis=1)

passed = df[df["result"] == True]

failed = df[df["result"] == False]

pass_percentage = (len(passed) / len(df)) * 100

fail_percentage = (len(failed) / len(df)) * 100

print("\n========== PASS AND FAIL ANALYSIS ==========")

print("Passed Students:", len(passed))
print("Failed Students:", len(failed))

print("Pass Percentage:", round(pass_percentage, 2), "%")
print("Fail Percentage:", round(fail_percentage, 2), "%")


# ==========================================
# 6. SUBJECT-WISE AVERAGE
# ==========================================

subject_averages = df[subjects].mean()

print("\n========== SUBJECT AVERAGES ==========")

print(subject_averages)

weakest_subject = subject_averages.idxmin()

print("\nWeakest Subject:", weakest_subject)
print("Average Marks:", round(subject_averages.min(), 2))


# ==========================================
# 7. RANK ALL STUDENTS
# ==========================================

df = df.sort_values(
    by="average",
    ascending=False
)

df["rank"] = range(1, len(df) + 1)

print("\n========== TOP 5 STUDENTS ==========")

print(
    df[["rank", "student", "total", "average"]]
    .head(5)
    .to_string(index=False)
)


# ==========================================
# 8. CREATE SUBJECT AVERAGE BAR CHART
# ==========================================

plt.figure(figsize=(8, 5))

subject_averages.plot(kind="bar")

plt.title("Average Marks by Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")

plt.ylim(0, 100)

plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig("subject_averages.png")

plt.show()


# ==========================================
# 9. CREATE PASS AND FAIL CHART
# ==========================================

plt.figure(figsize=(6, 5))

plt.pie(
    [len(passed), len(failed)],
    labels=["Passed", "Failed"],
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Student Pass and Fail Percentage")

plt.savefig("pass_fail_chart.png")

plt.show()


# ==========================================
# 10. SAVE ANALYSIS RESULTS
# ==========================================

df.to_csv("student_analysis_results.csv", index=False)

# Save top 5 students separately

df.head(5).to_csv("top_5_students.csv", index=False)


# ==========================================
# 11. FINAL SUMMARY
# ==========================================

print("\n======================================")
print("       PROJECT COMPLETED SUCCESSFULLY")
print("======================================")

print("Total Students:", len(df))
print("Topper:", topper["student"])
print("Topper Average:", topper["average"])

print("Pass Percentage:", round(pass_percentage, 2), "%")

print("Weakest Subject:", weakest_subject)

print("\nFiles Generated:")
print("1. subject_averages.png")
print("2. pass_fail_chart.png")
print("3. student_analysis_results.csv")
print("4. top_5_students.csv")

print("\nThank you!")




# ==========================================
# 8. SUBJECT AVERAGE BAR CHART
# ==========================================

plt.figure(figsize=(8, 5))

subject_averages.plot(kind="bar")

plt.title("Average Marks by Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 100)

plt.tight_layout()
plt.savefig("01_subject_average.png")
plt.show()


# ==========================================
# 9. TOP 10 STUDENTS CHART
# ==========================================

top10 = df.head(10)

plt.figure(figsize=(9, 5))

plt.barh(top10["student"], top10["average"])

plt.title("Top 10 Students")
plt.xlabel("Average Marks")
plt.ylabel("Students")
plt.gca().invert_yaxis()

plt.tight_layout()
plt.savefig("02_top10_students.png")
plt.show()


# ==========================================
# 10. INDIVIDUAL STUDENT MARKS
# ==========================================

plt.figure(figsize=(13, 6))

df.plot(
    x="student",
    y=subjects,
    kind="bar",
    figsize=(13, 6)
)

plt.title("Individual Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("03_individual_marks.png")
plt.show()


# ==========================================
# 11. PASS VS FAIL PIE CHART
# ==========================================

plt.figure(figsize=(7, 6))

plt.pie(
    [len(passed), len(failed)],
    labels=["Passed", "Failed"],
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Pass vs Fail Percentage")

plt.savefig("04_pass_fail.png")
plt.show()


# ==========================================
# 12. STUDENT MARKS DISTRIBUTION
# ==========================================

plt.figure(figsize=(8, 5))

plt.hist(
    df["average"],
    bins=8,
    edgecolor="black"
)

plt.title("Distribution of Student Average Marks")
plt.xlabel("Average Marks")
plt.ylabel("Number of Students")

plt.tight_layout()
plt.savefig("05_marks_distribution.png")
plt.show()


# ==========================================
# 13. SUBJECT-WISE BOX PLOT
# ==========================================

plt.figure(figsize=(8, 5))

plt.boxplot(
    [df[subject] for subject in subjects],
    tick_labels=subjects
)

plt.title("Subject-wise Marks Distribution")
plt.xlabel("Subjects")
plt.ylabel("Marks")

plt.tight_layout()
plt.savefig("06_subject_boxplot.png")
plt.show()


# ==========================================
# 14. STUDENT AVERAGE LINE GRAPH
# ==========================================

plt.figure(figsize=(12, 5))

plt.plot(
    df["student"],
    df["average"],
    marker="o",
    linestyle="-"
)

plt.title("Student Average Performance")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.xticks(rotation=45)

plt.grid(True)
plt.tight_layout()

plt.savefig("07_student_performance.png")
plt.show()


# ==========================================
# 15. SUBJECT CORRELATION HEATMAP
# ==========================================

correlation = df[subjects].corr()

plt.figure(figsize=(7, 6))

plt.imshow(correlation, cmap="coolwarm", vmin=-1, vmax=1)

plt.colorbar(label="Correlation")

plt.xticks(
    range(len(subjects)),
    subjects,
    rotation=45
)

plt.yticks(
    range(len(subjects)),
    subjects
)

for i in range(len(subjects)):
    for j in range(len(subjects)):
        plt.text(
            j, i,
            round(correlation.iloc[i, j], 2),
            ha="center",
            va="center"
        )

plt.title("Subject Marks Correlation Heatmap")
plt.tight_layout()

plt.savefig("08_correlation_heatmap.png")
plt.show()


# ==========================================
# 16. SUBJECT-WISE PASS COUNT
# ==========================================

subject_pass_counts = (df[subjects] >= 40).sum()

plt.figure(figsize=(8, 5))

subject_pass_counts.plot(
    kind="bar"
)

plt.title("Number of Students Passed in Each Subject")
plt.xlabel("Subjects")
plt.ylabel("Number of Students")

plt.tight_layout()

plt.savefig("09_subject_pass_count.png")
plt.show()


print("\nAll 9 graphs generated successfully!")

