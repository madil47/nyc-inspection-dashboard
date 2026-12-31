import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st
sns.set_theme(style="whitegrid")
def finish(fig, ax, title, x="", y=""):
	ax.set_title(title, loc="left", weight="bold"); ax.set_xlabel(x); ax.set_ylabel(y)
	fig.tight_layout(); st.pyplot(fig); plt.close(fig)
def render_charts(visits, rows):
	keys = ["camis", "inspection_date", "inspection_type"]
	counts = rows.groupby(keys, dropna=False).violation_code.count().rename("violations").reset_index()
	v = visits.merge(counts, on=keys, how="left")
	s = v.dropna(subset=["score"])
	st.subheader("Inspection patterns"); st.caption("Charts update together. Violation counts reflect matching rows.")
	a, b = st.columns(2)
	with a: fig, ax = plt.subplots(figsize=(6, 4)); g = v.grade.value_counts(); wedges, _, _ = ax.pie(g.values, autopct=lambda p: f"{p:.0f}%" if p >= 5 else "", startangle=90); ax.legend(wedges, g.index, title="Grade", loc="center left", bbox_to_anchor=(1, .5), fontsize=8); finish(fig, ax, "Grade distribution")
	with b: fig, ax = plt.subplots(figsize=(6, 4)); sns.histplot(data=s, x="score", bins=25, color="teal", ax=ax) if len(s) else ax.text(.3, .5, "No scores"); finish(fig, ax, "Score distribution", "Score", "Inspections")
	a, b = st.columns(2)
	with a: fig, ax = plt.subplots(figsize=(6, 4)); t = s.groupby(s.inspection_date.dt.to_period("M")).score.mean(); ax.plot(t.index.to_timestamp(), t.values, color="teal"); finish(fig, ax, "Monthly mean score", "Month", "Mean score")
	with b: fig, ax = plt.subplots(figsize=(6, 4)); sns.barplot(data=s, x="boro", y="score", errorbar=None, color="teal", ax=ax) if len(s) else ax.text(.3, .5, "No scores"); ax.tick_params(axis="x", labelrotation=20); finish(fig, ax, "Mean score by borough", "Borough", "Mean score")
	a, b = st.columns(2)
	with a: fig, ax = plt.subplots(figsize=(6, 4)); sns.scatterplot(data=s, x="violations", y="score", alpha=.35, color="teal", ax=ax) if len(s) else ax.text(.3, .5, "No scores"); finish(fig, ax, "Score vs violation count", "Violations", "Score")
	with b: fig, ax = plt.subplots(figsize=(6, 4)); sns.boxplot(data=s, x="boro", y="score", color="teal", ax=ax) if len(s) else ax.text(.3, .5, "No scores"); ax.tick_params(axis="x", labelrotation=20); finish(fig, ax, "Score spread by borough", "Borough", "Score")
	a, b = st.columns(2)
	with a: fig, ax = plt.subplots(figsize=(6, 4)); corr = v[["score", "violations", "latitude", "longitude"]].corr(); sns.heatmap(corr, annot=True, vmin=-1, vmax=1, cmap="BrBG", ax=ax); finish(fig, ax, "Numeric correlations")
	with b: fig, ax = plt.subplots(figsize=(6, 4)); t = v.groupby(v.inspection_date.dt.to_period("M")).size().cumsum(); ax.fill_between(t.index.to_timestamp(), t.values, color="teal", alpha=.5); finish(fig, ax, "Cumulative inspections", "Month", "Inspections")
	a, b = st.columns(2); top = v.cuisine_description.value_counts().head(10).index
	with a: fig, ax = plt.subplots(figsize=(6, 4)); sns.countplot(data=v[v.cuisine_description.isin(top)], y="cuisine_description", order=top, color="teal", ax=ax); finish(fig, ax, "Top cuisines by inspections", "Inspections", "")
	good = s.groupby("grade").filter(lambda x: len(x) >= 2 and x.score.nunique() > 1)
	with b: fig, ax = plt.subplots(figsize=(6, 4)); sns.violinplot(data=good, x="grade", y="score", color="teal", cut=0, ax=ax) if len(good) else ax.text(.3, .5, "Not enough scores"); finish(fig, ax, "Score density by grade", "Grade", "Score")
