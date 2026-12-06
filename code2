import json
import sqlite3
import streamlit as st
from Multi_Agent_Research_Assistant import (
    ResearcherAgent,
    FactCheckerAgent,
    WriterAgent,
)

# --- SQLite Setup ---
conn = sqlite3.connect("reports.db", check_same_thread=False)
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS reports (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        topic TEXT,
        title TEXT,
        summary TEXT,
        bullet_points TEXT
    )
""")
conn.commit()

def save_report(topic: str, report):
    cursor.execute(
        "INSERT INTO reports (topic, title, summary, bullet_points) VALUES (?, ?, ?, ?)",
        (topic, report.title, report.summary, json.dumps(report.bullet_points)),
    )
    conn.commit()

# --- Streamlit Web UI ---
st.title("🕵️ Multi-Agent Research Assistant")

topic = st.text_input("Enter a topic to research:")

if st.button("Start Research") and topic:
    researcher = ResearcherAgent()
    fact_checker = FactCheckerAgent()
    writer = WriterAgent()

    with st.status("Agents are working...", expanded=True) as status:
        st.write("🔍 **ResearcherAgent** is searching the web and gathering notes...")
        raw_notes = researcher.research(topic)

        st.write("✅ **FactCheckerAgent** is verifying the claims...")
        verified_notes = fact_checker.verify(topic, raw_notes)

        st.write("✍️ **WriterAgent** is formatting the final report...")
        final_report = writer.write_report(verified_notes)

        save_report(topic, final_report)
        status.update(label="Research complete & saved!", state="complete")

    st.subheader(final_report.title)
    st.write(final_report.summary)
    for bullet in final_report.bullet_points:
        st.markdown(f"- {bullet}")

# --- Past Reports Sidebar ---
st.sidebar.header("📚 Saved Reports")
cursor.execute("SELECT id, title, summary, bullet_points FROM reports ORDER BY id DESC")
for row in cursor.fetchall():
    with st.sidebar.expander(row[1]):
        st.write(row[2])
        for b in json.loads(row[3]):
            st.markdown(f"- {b}")
