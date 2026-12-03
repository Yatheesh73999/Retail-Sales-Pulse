# Retail Sales Pulse

An exploratory analysis and weekly data-quality pipeline for a six-month retail
transaction dataset. The notebook summarizes store, category, weekday, and
monthly performance, highlights outliers, and demonstrates validation of a
weekly JSON feed before aggregation.

## Project overview

The analysis is designed to help retail operations teams investigate performance
gaps across stores and product categories. It combines historical CSV data with
a weekly JSON response and a deliberately corrupted JSON fixture for validation
tests.

## Dataset

`MUC01_Retail_Sales_Dataset.csv` contains **107,836 transactions** from
January–June 2026, across 12 stores, six cities, and five product categories.
The weekly JSON response contains 4,291 records for June 24–30, 2026. The
corrupted response is a test fixture containing invalid records; use it only to
exercise the validation logic.

The supplied project files do not document the dataset's redistribution
license. Confirm that you have permission to publish the data before reusing it
outside this repository.

## Analysis snapshot

Results below were recomputed from the included CSV:

- Store S01 (Vijayawada) has the highest six-month revenue at **₹59.06 million**.
- Store S12 (Kakinada) has the lowest at **₹21.98 million**, about **62.8% below
  S01**.
- Electronics revenue decreases from **₹45.69 million in January** to
  **₹29.69 million in June**, a **35.0% decrease**.
- Average revenue per transaction is lowest on Tuesday (**₹4,017.71**) and
  highest on Saturday (**₹4,420.02**).

These are descriptive findings from the supplied data, not verified claims
about a real retail business.

## Repository contents

| File | Purpose |
| --- | --- |
| `MUC01_Retail_Sales_Pulse_Notebook.ipynb` | Main EDA and weekly pipeline walkthrough |
| `MUC01_Retail_Sales_Dataset.csv` | Historical transaction data used by the notebook and script |
| `MUC01_Weekly_Sales_API_Response.json` | Clean weekly API-response fixture |
| `MUC01_Weekly_Sales_API_Corrupt.json` | Invalid-data fixture for validation tests |
| `weekday_analysis.py` | Standalone weekday summary and chart generator |
| `weekday_analysis.png` | Example output from the weekday analysis script |
| `requirements.txt` | Python package requirements |

## Setup and run

Use Python 3.10 or later. Run commands from the repository root.

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python weekday_analysis.py
jupyter notebook MUC01_Retail_Sales_Pulse_Notebook.ipynb
```

The notebook loads the CSV and JSON files by relative path, so keep them in the
repository root when running it. The standalone script writes
`weekday_analysis.png` to the current directory.

## Validation behavior

The notebook checks the weekly response metadata and validates records before
aggregation. Its deliberately corrupted fixture demonstrates detection of
missing `units_sold`, negative revenue, and a store ID outside the known store
set. The example pipeline stops rather than silently dropping or correcting
invalid records.

## Limitations

- The weekly JSON files are static examples; this project does not call a live
  retail API or schedule a production job.
- The analysis is descriptive and does not establish why a store or category
  performs differently.
- Check dataset provenance and redistribution rights before publishing or
  reusing these files elsewhere.
