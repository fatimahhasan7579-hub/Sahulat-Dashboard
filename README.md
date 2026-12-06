# Sahulat Data Cleaning

A Python project for exploring and cleaning Sahulat booking, customer, and payment data, then exporting cleaned CSV files and simple charts.

## Project files

- `data_clean.py` — data exploration, cleaning, exports, and chart generation.
- `app.py` — Streamlit dashboard for bookings, customers, and payments.
- `bookings_cleaned.csv`, `customers_cleaned.csv`, `payments_cleaned.csv` — cleaned dataset outputs currently in the project.
- `chart.png`, `payments_chart.png` — chart images currently in the project.

## Requirements

- Python 3.9 or newer
- Packages listed in `requirements.txt`
- Input CSV files: `bookings_messy.csv`, `customers_messy.csv`, and `payments_messy.csv`

The input CSV files are not currently included in this repository. Place them in the project folder before running the script. The script was originally exported from Google Colab and currently uses `/content/` input paths and notebook-only `display()` calls, so those lines need adapting for a local Python run.

## Setup

```bash
python -m venv .venv
```

Activate the environment, then install dependencies:

```bash
python -m pip install -r requirements.txt
```

On Windows PowerShell, activate it with:

```powershell
.venv\Scripts\Activate.ps1
```

## Data cleaning overview

The script inspects missing values, data types, duplicates, and summary statistics; replaces invalid booking prices (`-1` and `9999999`) with the median; fills missing customer emails with `Unknown`; and writes cleaned CSV files and plots.

## Run

Launch the dashboard from the project folder:

```bash
streamlit run app.py
```

The dashboard reads the three cleaned CSV files from the same folder as `app.py`.

## Run the cleaning script

After adding the input CSV files and updating the Colab paths and `display()` calls in `data_clean.py` for your environment, run:

```bash
python data_clean.py
```

The cleaned CSV files and charts are written to the current working directory.
