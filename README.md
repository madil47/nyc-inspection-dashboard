# NYC Restaurant Inspection Explorer

An interactive Streamlit dashboard exploring a 20,000-row extract of NYC restaurant inspection results. This course project is not an official health rating or a representative sample of all NYC inspections.

## Data
Source: NYC DOHMH, NYC Open Data, Restaurant Inspection Results.
https://data.cityofnewyork.us/Health/DOHMH-New-York-City-Restaurant-Inspection-Results/43nn-pn8j
Original extract: data/43nn-pn8j.csv (20,000 rows). A row can represent a violation, not a unique inspection.
Data use: see NYC Open Data Terms of Use: https://opendata.cityofnewyork.us/overview/#termsofuse
No separate dataset-specific license was identified; consult the source and terms before reuse.

## Setup and run
Install Python 3. In this folder, run:
    py -m pip install -r requirements.txt
    py -m streamlit run app.py
Open the local URL in a browser. To explore the notebook: py -m jupyter notebook

## Using the dashboard
Sidebar controls filter all KPI cards and charts together. Reset restores defaults.
Charts use deduplicated inspections; violation counts use matching filtered rows. Missing values are omitted where needed.
The extract may be biased or incomplete. Correlation is not causation. Confirm the dataset with the instructor.

## Suggested demo (5-10 minutes)
1. Introduce the source, extract and inspection-versus-violation unit (1 min).
2. Walk through EDA, missing data, duplicates and cleaning (2 min).
3. Change borough, date, cuisine and score filters; demonstrate search and reset (2 min).
4. Compare KPIs and the 10 charts; explain one observed pattern (2 min).
5. Discuss extract bias, missing values and why correlation is not causation (1 min).
