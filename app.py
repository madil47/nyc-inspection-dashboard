from pathlib import Path
import pandas as pd
import streamlit as st
from filters import apply_filters
from charts import render_charts
st.set_page_config(page_title="NYC Inspection Explorer", page_icon="🍽️", layout="wide")
DATA = Path(__file__).parent / "data" / "43nn-pn8j.csv"
@st.cache_data
def load_data():
	df = pd.read_csv(DATA, low_memory=False).drop_duplicates()
	df["inspection_date"] = pd.to_datetime(df["inspection_date"], errors="coerce")
	df.loc[df.inspection_date.dt.year < 2000, "inspection_date"] = pd.NaT
	df[["score", "latitude", "longitude"]] = df[["score", "latitude", "longitude"]].apply(pd.to_numeric, errors="coerce")
	for col in ["boro", "cuisine_description", "grade", "dba", "critical_flag", "inspection_type"]:
		df[col] = df[col].fillna("Unknown").astype(str).str.strip().replace("", "Unknown")
	df.loc[~df.latitude.between(40, 42), "latitude"] = float("nan")
	df.loc[~df.longitude.between(-75, -73), "longitude"] = float("nan")
	return df.dropna(subset=["inspection_date"])
st.title("NYC Restaurant Inspection Explorer")
st.caption("A 20,000-row NYC Open Data extract • Explore inspection scores, grades and patterns")
if not DATA.exists(): st.error("Missing data/43nn-pn8j.csv"); st.stop()
df = load_data()
if df.empty: st.warning("No valid inspection dates in the extract."); st.stop()
filtered = apply_filters(df)
if filtered.empty: st.info("No records match. Adjust or reset the filters."); st.stop()
visits = filtered.drop_duplicates(subset=["camis", "inspection_date", "inspection_type"])
a, b, c, d = st.columns(4)
a.metric("Inspections", f"{len(visits):,}")
b.metric("Restaurants", f"{visits.camis.nunique():,}")
c.metric("Median score", f"{visits.score.median():.1f}" if visits.score.notna().any() else "N/A")
d.metric("Violation rows", f"{filtered.violation_code.notna().sum():,}")
render_charts(visits, filtered)
with st.expander("Filtered records and methodology"):
	st.caption("Rows represent violations, so an inspection can appear more than once. Inspection charts deduplicate by restaurant, date and type. Missing or 1900 dates are excluded; missing scores stay missing.")
	st.dataframe(filtered.head(200), use_container_width=True)
st.caption("Source: [NYC Open Data](https://data.cityofnewyork.us/d/43nn-pn8j). Limited extract, not the full dataset.")