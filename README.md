# DA Insight – Automated Placement Data Quality Analyzer

## Project Overview
This project analyzes placement datasets to identify data quality issues using rule-based analytics.
It helps ensure that student placement data is accurate, consistent, and reliable before visualization
or decision-making.

## Dataset Used
- Placement dataset (CSV format)
- Attributes include CGPA, branch, placement status, salary, and internships

## Key Checks Performed
- Missing value detection
- Duplicate record identification
- CGPA range validation (0–10)
- Placement–salary logical consistency

## Technologies Used
- Python
- Pandas

## How to Run
1. Place your dataset in the project folder
2. Update `DATA_FILE` in `main.py`
3. Run:
   ```bash
   python main.py
