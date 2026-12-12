import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# -----------------------------
# 1. Load the dataset
# -----------------------------
DATA_FILE = "Placement_Data.csv"
OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_FILE)
print("Dataset loaded successfully!")
print("Original shape:", df.shape)
print(df.head())

# -----------------------------
# 2. Explore the dataset
# -----------------------------
print("\nColumns:", df.columns.tolist())
print("\nDataset information:")
df.info()
print("\nSummary statistics:")
print(df.describe(include="all"))
print("\nMissing values:\n", df.isnull().sum())
print("\nDuplicate rows:", df.duplicated().sum())
print("\nPlacement counts:\n", df["status"].value_counts(dropna=False))

# -----------------------------
# 3. Clean the dataset
# -----------------------------
df_clean = df.copy()
df_clean.columns = df_clean.columns.str.strip().str.lower()
df_clean = df_clean.drop_duplicates()

numeric_cols = ["ssc_p", "hsc_p", "degree_p", "etest_p", "mba_p", "salary"]
for col in numeric_cols:
    df_clean[col] = pd.to_numeric(df_clean[col], errors="coerce")

text_cols = ["gender", "hsc_s", "degree_t", "workex", "specialisation", "status"]
for col in text_cols:
    df_clean[col] = df_clean[col].astype("string").str.strip()

df_clean = df_clean.dropna(subset=["status"])
df_clean["status"] = df_clean["status"].str.title()

# Keep records with the core academic values needed for comparison.
core_cols = ["ssc_p", "hsc_p", "degree_p", "mba_p"]
df_clean = df_clean.dropna(subset=core_cols)

print("\nCleaned shape:", df_clean.shape)
print("Remaining missing values:\n", df_clean.isnull().sum())

# -----------------------------
# 4. Overall placement summary
# -----------------------------
total_students = len(df_clean)
placed_mask = df_clean["status"].str.lower().eq("placed")
not_placed_mask = df_clean["status"].str.lower().eq("not placed")

placed_students = int(placed_mask.sum())
not_placed_students = int(not_placed_mask.sum())
placement_rate = (placed_students / total_students * 100) if total_students else 0

print("\n===== PLACEMENT SUMMARY =====")
print(f"Total student records: {total_students}")
print(f"Placed students: {placed_students}")
print(f"Not placed students: {not_placed_students}")
print(f"Placement rate: {placement_rate:.2f}%")

summary = pd.DataFrame({
    "Metric": ["Total Students", "Placed Students", "Not Placed Students", "Placement Rate (%)"],
    "Value": [total_students, placed_students, not_placed_students, round(placement_rate, 2)]
})
summary.to_csv(OUTPUT_DIR / "placement_summary.csv", index=False)

# -----------------------------
# 5. Salary analysis (placed students only)
# -----------------------------
placed = df_clean.loc[placed_mask].copy()
salary = placed["salary"].dropna()
salary = salary[salary > 0]

print("\n===== SALARY ANALYSIS =====")
if not salary.empty:
    print(f"Average salary: ₹{salary.mean():,.0f}")
    print(f"Median salary: ₹{salary.median():,.0f}")
    print(f"Highest salary: ₹{salary.max():,.0f}")
    print(f"Lowest salary: ₹{salary.min():,.0f}")

    plt.figure(figsize=(9, 5))
    plt.hist(salary, bins=15, edgecolor="black")
    plt.title("Salary Distribution of Placed Students")
    plt.xlabel("Annual salary (₹; synthetic sample data)")
    plt.ylabel("Number of Students")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "salary_distribution.png", dpi=150)
    plt.show()
else:
    print("No valid salary records available.")

# -----------------------------
# 6. Placement by work experience
# -----------------------------
def placement_group_summary(data, group_col):
    result = data.groupby(group_col, dropna=False).agg(
        Total_Students=("status", "size"),
        Placed_Students=("status", lambda s: s.str.lower().eq("placed").sum())
    )
    result["Placement_Rate_Percent"] = (
        result["Placed_Students"] / result["Total_Students"] * 100
    ).round(2)
    return result

workex_summary = placement_group_summary(df_clean, "workex")
print("\n===== PLACEMENT BY WORK EXPERIENCE =====")
print(workex_summary)
workex_summary.to_csv(OUTPUT_DIR / "work_experience_analysis.csv")

workex_summary["Placement_Rate_Percent"].plot(
    kind="bar", figsize=(7, 5), title="Placement Rate by Work Experience"
)
plt.xlabel("Work Experience")
plt.ylabel("Placement rate (%)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "placement_by_workex.png", dpi=150)
plt.show()

# -----------------------------
# 7. Placement by specialization
# -----------------------------
specialisation_summary = placement_group_summary(df_clean, "specialisation")
print("\n===== PLACEMENT BY SPECIALISATION =====")
print(specialisation_summary)
specialisation_summary.to_csv(OUTPUT_DIR / "specialisation_analysis.csv")

specialisation_summary["Placement_Rate_Percent"].plot(
    kind="bar", figsize=(8, 5), title="Placement Rate by Specialisation"
)
plt.xlabel("Specialisation")
plt.ylabel("Placement rate (%)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "placement_by_specialisation.png", dpi=150)
plt.show()

# -----------------------------
# 8. Academic score comparison
# -----------------------------
academic_cols = ["ssc_p", "hsc_p", "degree_p", "mba_p"]
academic_summary = df_clean.groupby("status")[academic_cols].mean().round(2)
print("\n===== AVERAGE ACADEMIC SCORES BY STATUS =====")
print(academic_summary)
academic_summary.to_csv(OUTPUT_DIR / "academic_analysis.csv")

academic_summary.plot(
    kind="bar", figsize=(9, 5), title="Average Academic Scores by Placement Status"
)
plt.xlabel("Placement status")
plt.ylabel("Average percentage")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "academic_scores_by_status.png", dpi=150)
plt.show()

# -----------------------------
# 9. NumPy statistics
# -----------------------------
print("\n===== NUMPY STATISTICS =====")
for col in academic_cols:
    values = df_clean[col].dropna().to_numpy()
    if values.size:
        print(f"\n{col}:")
        print("Mean:", round(np.mean(values), 2))
        print("Median:", round(np.median(values), 2))
        print("Standard deviation:", round(np.std(values), 2))
        print("25th percentile:", round(np.percentile(values, 25), 2))
        print("75th percentile:", round(np.percentile(values, 75), 2))

# -----------------------------
# 10. Correlation with salary
# -----------------------------
salary_data = placed[academic_cols + ["salary"]].dropna()
salary_data = salary_data[salary_data["salary"] > 0]
if len(salary_data) >= 2:
    salary_corr = salary_data.corr(numeric_only=True)["salary"].drop("salary")
    print("\n===== CORRELATION OF ACADEMICS WITH SALARY =====")
    print(salary_corr.sort_values(ascending=False))
    salary_corr.to_csv(OUTPUT_DIR / "academic_salary_correlation.csv", header=["Correlation"])
else:
    print("\nNot enough salary records for correlation analysis.")

# -----------------------------
# 11. Export cleaned data
# -----------------------------
df_clean.to_csv(OUTPUT_DIR / "cleaned_placement_data.csv", index=False)
print("\nAnalysis complete. All reports and charts are in:", OUTPUT_DIR.resolve())
