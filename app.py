import streamlit as st
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
from agents.listener_agent import ListenerAgent
from agents.recommendation_agent import RecommendationAgent
from agents.admin_agent import AdminAgent
from db import init_db

# --- Init DB ---
init_db()

listener = ListenerAgent()
recommender = RecommendationAgent()
admin = AdminAgent()

st.set_page_config(page_title="CalmSIH", page_icon="🌱")

st.title("🌱 CalmSIH - Mental Health Companion")
st.subheader("AI Listener + Mood Tracker")
st.caption("Share your thoughts safely 💬")

# --- User input ---
user_input = st.text_area("How are you feeling today?")

if st.button("Submit"):
    mood = listener.analyze_mood(user_input)
    rec = recommender.get_recommendation(mood)

    # Save in DB
    conn = sqlite3.connect("calm_sih.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO mood_logs(user, mood) VALUES (?, ?)", ("student", mood))
    conn.commit()
    conn.close()

    st.write("### AI Response:")
    st.success(mood)

    st.write("### Recommendation:")
    st.info(rec)

# --- Mood History ---
st.subheader("📊 Mood History Visualization")
conn = sqlite3.connect("calm_sih.db")
df = pd.read_sql("SELECT * FROM mood_logs", conn)
conn.close()

if not df.empty:
    st.dataframe(df)

    counts = df["mood"].value_counts()
    fig, ax = plt.subplots()
    counts.plot(kind="bar", ax=ax)
    st.pyplot(fig)

# --- Weekly Report ---
st.subheader("📌 Weekly Summary")
report = admin.generate_report()
st.markdown(report)
