import os
import streamlit as st
from groq import Groq
from ddgs import DDGS
from pydantic import BaseModel

MODEL_NAME = "llama-3.3-70b-versatile"

client = Groq(api_key=st.secrets.get("GROQ_API_KEY", os.environ.get("GROQ_API_KEY")))

class ResearchReport(BaseModel):
    title: str
    summary: str
    bullet_points: list[str]

class ResearcherAgent:
    def search_web(self, topic: str) -> str:
        results = DDGS().text(topic, max_results=5)
        return "\n".join([f"- {r['title']}: {r['body']} ({r['href']})" for r in results])

    def research(self, topic: str) -> str:
        web_data = self.search_web(topic)
        prompt = f"Using the search results below, write detailed research notes on: {topic}\n\nSearch Results:\n{web_data}"
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content

class FactCheckerAgent:
    def verify(self, topic: str, notes: str) -> str:
        prompt = f"Fact-check these research notes about '{topic}'. Remove or correct any unsupported claims and return clean, verified notes:\n\n{notes}"
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content

class WriterAgent:
    def write_report(self, verified_notes: str) -> ResearchReport:
        prompt = (
            "Turn these verified notes into a well-structured report. "
            "Respond ONLY with valid JSON matching this schema: "
            '{"title": "string", "summary": "string", "bullet_points": ["string"]}\n\n'
            f"Notes:\n{verified_notes}"
        )
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"},
        )
        return ResearchReport.model_validate_json(response.choices[0].message.content)
