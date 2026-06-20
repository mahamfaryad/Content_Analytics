import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# Page Setup
st.set_page_config(page_title="Creator Insights", layout="wide")
st.title("🎬 Digital Content Performance & Mystery Channel Analytics")
st.markdown("Data-driven optimization for video performance metrics and subscriber retention.")

# Synthetic Creator Channel Data Generator
@st.cache_data
def load_creator_data():
    np.random.seed(25)
    topics = ['Unsolved Mysteries', 'Educational Quizzes', 'Tech Tutorials', 'Dark Secrets History']
    data = {
        'Video_ID': [f"VID-{i:03d}" for i in range(101, 151)],
        'Video_Title': np.random.choice(topics, size=50),
        'Views': np.random.randint(500, 85000, size=50),
        'CTR_Percentage': np.random.uniform(2.5, 14.5, size=50).round(1),
        'Watch_Time_Hours': np.random.randint(50, 4000, size=50),
        'Subscribers_Gained': np.random.randint(-10, 500, size=50)
    }
    return pd.DataFrame(data)

df_creator = load_creator_data()

# KPI metrics at the top
m1, m2, m3 = st.columns(3)
with m1:
    st.metric("Total Channel Views", f"{df_creator['Views'].sum():,}")
with m2:
    st.metric("Average Thumbnail CTR", f"{df_creator['CTR_Percentage'].mean():.2f}%")
with m3:
    st.metric("Total Subscribers Gained", f"{df_creator['Subscribers_Gained'].sum():,}")

st.markdown("---")

# Visualizations
c1, c2 = st.columns(2)

with c1:
    st.subheader("📌 Video Category vs Engagement (Views)")
    df_grouped = df_creator.groupby('Video_Title')['Views'].sum().reset_index()
    fig_bar = px.bar(df_grouped, x='Video_Title', y='Views', color='Video_Title',
                     title="Total Views Acquired by Content Theme",
                     color_discrete_sequence=px.colors.sequential.Sunsetdark)
    st.plotly_chart(fig_bar, use_container_width=True)

with c2:
    st.subheader("🎯 Thumbnail Performance Matrix (CTR vs Views)")
    fig_scat = px.scatter(df_creator, x='CTR_Percentage', y='Views', 
                          size='Watch_Time_Hours', color='Video_Title',
                          title="How Click-Through-Rate Affects Video Recommendation")
    st.plotly_chart(fig_scat, use_container_width=True)