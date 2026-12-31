import numpy as np
import streamlit as st
def apply_filters(df):
	side = st.sidebar
	side.header("Explore the data")
	low = int(np.floor(df.score.min())) if df.score.notna().any() else 0
	high = max(low + 1, int(np.ceil(df.score.max()))) if df.score.notna().any() else low + 1
	if side.button("Reset filters"):
		st.session_state.update({"borough": "All", "cuisine": [], "grade": [], "dates": (df.inspection_date.min().date(), df.inspection_date.max().date()), "score": (low, high), "missing": True, "query": ""})
		st.rerun()
	b = side.selectbox("Borough", ["All"] + sorted(df.boro.unique()), key="borough")
	c = side.multiselect("Cuisine", sorted(df.cuisine_description.unique()), key="cuisine")
	g = side.multiselect("Grade", sorted(df.grade.unique()), key="grade")
	dates = side.date_input("Inspection dates", (df.inspection_date.min().date(), df.inspection_date.max().date()), key="dates")
	low = int(np.floor(df.score.min())) if df.score.notna().any() else 0
	high = max(low + 1, int(np.ceil(df.score.max()))) if df.score.notna().any() else low + 1
	scores = side.slider("Inspection score", low, high, (low, high), key="score")
	missing = side.checkbox("Include missing scores", True, key="missing")
	query = side.text_input("Restaurant name contains", key="query")
	if len(dates) != 2: return df.iloc[0:0]
	mask = df.inspection_date.dt.date.between(dates[0], dates[1])
	if b != "All": mask &= df.boro.eq(b)
	if c: mask &= df.cuisine_description.isin(c)
	if g: mask &= df.grade.isin(g)
	mask &= df.score.between(*scores) | (df.score.isna() & missing)
	if query: mask &= df.dba.str.contains(query, case=False, regex=False, na=False)
	return df.loc[mask].copy()