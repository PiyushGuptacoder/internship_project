Task 01 - Prepare Time Series

This is my submission for the Swynex ML Engineer Internship (Task 01). The goal was to sort the given demand forecasting data by SKU and date, and check for any missing dates (gaps) without using future values.

Files in this folder:

practice-data.csv - original input file (kept unchanged, 160 rows, 4 columns: date, sku, units, promotion)

data-dictionary.csv - field details

task1.ipynb - Jupyter notebook with all sorting, gap detection, and test code

clean-series.csv - final sorted output with gap check columns

validation-template.csv - results of the 3 test cases

What I did (workflow):

Loaded practice-data.csv in task1.ipynb.

Converted date to datetime format using pd.to_datetime().

Sorted the data by sku and date, then reset the index.

Checked for null values and duplicate (sku, date) rows.

Created days_since_prev using groupby('sku')['date'].diff().dt.days so it only looks at the previous row (no future values used).

Added an is_gap flag where days_since_prev > 1.

Saved the cleaned data to clean-series.csv.

Assumptions:

Data is expected to be daily for each SKU, so any jump of more than 1 day counts as a gap.

Missing values are not filled or replaced silently.

No future data (bfill or forward rolling) is used anywhere.

Validation tests:
Since practice-data.csv did not have any nulls, duplicates, or gaps, I also ran two small synthetic checks in the notebook to make sure the logic actually works:

T01 (Normal input): Ran on practice-data.csv (160 rows). Sorted cleanly with 0 nulls, 0 duplicates, and 0 gaps. Saved to clean-series.csv. (Pass)

T02 (Empty input): Tested with an empty DataFrame having the same columns. Ran without errors and gave 0 rows, 0 gaps. (Pass)

T03 (Synthetic gap): Created a test SKU (SKU-TEST) skipping 2026-01-02 (2026-01-01 to 2026-01-03). Correctly flagged days_since_prev = 2.0 and is_gap = True. (Pass)

All test results are recorded in validation-template.csv with cell references from task1.ipynb.
