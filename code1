import ollama
from ddgs import DDGS
from pydantic import BaseModel

MODEL_NAME = "llama3.2"  # Change this if you have a different model pulled (e.g., "llama3", "mistral", "gemma2")

class ResearchReport(BaseModel):
    title: str
    summary: str
    bullet_points: list[str]

class ResearcherAgent:
    def search_web(self, topic: str) -> str:
        results = DDGS().text(topic, max_results=5)
        formatted = "\n".join(
            [f"- {r['title']}: {r['body']} ({r['href']})" for r in results]
        )
        return formatted

    def research(self, topic: str) -> str:
        web_data = self.search_web(topic)
        prompt = (
            f"Using the search results below, write detailed research notes on: {topic}\n\n"
            f"Search Results:\n{web_data}"
        )
        response = ollama.chat(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
        )
        return response["message"]["content"]

class FactCheckerAgent:
    def verify(self, topic: str, notes: str) -> str:
        prompt = (
            f"Fact-check these research notes about '{topic}'. "
            f"Remove or correct any unsupported claims and return clean, verified notes:\n\n{notes}"
        )
        response = ollama.chat(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
        )
        return response["message"]["content"]

class WriterAgent:
    def write_report(self, verified_notes: str) -> ResearchReport:
        prompt = f"Turn these verified notes into a well-structured report:\n\n{verified_notes}"
        response = ollama.chat(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
            format=ResearchReport.model_json_schema(),
        )
        return ResearchReport.model_validate_json(response["message"]["content"])
