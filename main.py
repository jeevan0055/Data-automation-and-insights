import pandas as pd
from datetime import datetime

# ---------- CONFIG ----------
DATA_FILE = "sample_data.csv"   # later replace with placementdata.csv
REPORT_FILE = "report.txt"

# ---------- LOAD DATA ----------
def load_data(file_path):
    return pd.read_csv(file_path)

# ---------- DATA QUALITY CHECKS ----------
def check_missing_values(df):
    return df.isnull().sum()

def check_duplicates(df):
    return df.duplicated().sum()

def check_invalid_cgpa(df):
    return df[(df["CGPA"] < 0) | (df["CGPA"] > 10)]

def check_placement_salary_logic(df):
    return df[(df["Placed"] == "Yes") & (df["Salary"].isnull())]

# ---------- REPORT GENERATION ----------
def generate_report(df):
    report_lines = []
    report_lines.append("PLACEMENT DATA QUALITY REPORT")
    report_lines.append(f"Generated on: {datetime.now()}\n")

    # Missing values
    report_lines.append("1. Missing Values:")
    missing = check_missing_values(df)
    report_lines.append(missing.to_string())
    report_lines.append("")

    # Duplicates
    report_lines.append("2. Duplicate Records:")
    report_lines.append(f"Total duplicates found: {check_duplicates(df)}\n")

    # Invalid CGPA
    report_lines.append("3. Invalid CGPA Records (CGPA < 0 or > 10):")
    invalid_cgpa = check_invalid_cgpa(df)
    report_lines.append(invalid_cgpa.to_string() if not invalid_cgpa.empty else "None")
    report_lines.append("")

    # Placement vs Salary logic
    report_lines.append("4. Placed Students Without Salary:")
    logic_errors = check_placement_salary_logic(df)
    report_lines.append(logic_errors.to_string() if not logic_errors.empty else "None")
    report_lines.append("\nConclusion:")
    report_lines.append(
        "The analysis indicates data quality issues that should be resolved "
        "before using the dataset for analytics or dashboarding purposes. "
        "Addressing missing values, invalid CGPA ranges, and placement–salary "
        "inconsistencies will improve decision reliability."
    )


    return "\n".join(report_lines)

# ---------- MAIN ----------
if __name__ == "__main__":
    df = load_data(DATA_FILE)
    report = generate_report(df)

    with open(REPORT_FILE, "w") as f:
        f.write(report)

    print("Data Quality Analysis Completed.")
    print(f"Report generated: {REPORT_FILE}")
