# app.py
import streamlit as st
import pandas as pd
import numpy as np
from pathlib import Path
import plotly.express as px

# ---------- Load data ----------
DATA_PATH = Path("data/processed/pandas_answers_sample.csv")

@st.cache_data
def load_data():
    if not DATA_PATH.exists():
        st.error(f"Data file not found at {DATA_PATH}. Make sure you have a sample CSV.")
        return pd.DataFrame()
    df = pd.read_csv(DATA_PATH)
    # Ensure creation_date is datetime
    if 'creation_date' in df.columns:
        df['creation_date'] = pd.to_datetime(df['creation_date'], errors='coerce')
    # Add knowledge_decay column if missing (fallback)
    if 'knowledge_decay' not in df.columns:
        df['knowledge_decay'] = np.where(
            (df['score'] < 0) & (df.get('is_accepted', 0) == 0),
            1, 0
        )
    return df

df = load_data()
if df.empty:
    st.stop()

# ---------- Sidebar Filters ----------
st.sidebar.header("Filters")
min_score = st.sidebar.number_input("Minimum score", min_value=int(df['score'].min()), max_value=int(df['score'].max()), value=int(df['score'].min()))
max_score = st.sidebar.number_input("Maximum score", min_value=int(df['score'].min()), max_value=int(df['score'].max()), value=int(df['score'].max()))
decay_filter = st.sidebar.selectbox("Knowledge decay", options=["All", "Decayed", "Not decayed"])

# Apply filters
filtered_df = df[(df['score'] >= min_score) & (df['score'] <= max_score)]
if decay_filter == "Decayed":
    filtered_df = filtered_df[filtered_df['knowledge_decay'] == 1]
elif decay_filter == "Not decayed":
    filtered_df = filtered_df[filtered_df['knowledge_decay'] == 0]

# ---------- Main Dashboard ----------
st.title("📊 Knowledge Decay Tracker")
st.markdown("Explore Stack Overflow answers and their knowledge decay status.")

st.subheader("Filtered Answers")
st.dataframe(filtered_df)

# ---------- Charts ----------
st.subheader("Knowledge Decay Distribution")
decay_counts = filtered_df['knowledge_decay'].value_counts().rename({0: "Not Decayed", 1: "Decayed"})
fig = px.pie(
    names=decay_counts.index,
    values=decay_counts.values,
    title="Knowledge Decay Distribution"
)
st.plotly_chart(fig, use_container_width=True)

st.subheader("Score over Time")
if 'creation_date' in filtered_df.columns:
    fig2 = px.scatter(
        filtered_df,
        x='creation_date',
        y='score',
        color=filtered_df['knowledge_decay'].map({0: "Not Decayed", 1: "Decayed"}),
        labels={"color": "Knowledge Decay"},
        title="Answer Score Over Time"
    )
    st.plotly_chart(fig2, use_container_width=True)
