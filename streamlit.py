import streamlit as st
import pandas as pd
import requests
import plotly.express as px

st.set_page_config(page_title="Sentiment Dashboard", layout="wide")
st.title("📊 Product Review Sentiment Dashboard")

with st.spinner("Fetching and analyzing reviews..."):
    response = requests.get("http://localhost:8000/analyze_reviews")
    data = response.json()

df = pd.DataFrame(data)
df["date"] = pd.to_datetime(df["date"])

st.write("### Reviews Overview")
st.dataframe(df)

# Sentiment over time
sentiment_over_time = df.groupby(["date", "sentiment"]).size().reset_index(name="count")

fig = px.line(
    sentiment_over_time, x="date", y="count", color="sentiment", markers=True, title="Sentiment Trend Over Time"
)
st.plotly_chart(fig, use_container_width=True)

# Pie chart
sentiment_dist = df["sentiment"].value_counts().reset_index()
sentiment_dist.columns = ["sentiment", "count"]  # rename for clarity

fig2 = px.pie(sentiment_dist, names="sentiment", values="count", title="Sentiment Distribution")
st.plotly_chart(fig2, use_container_width=True)
