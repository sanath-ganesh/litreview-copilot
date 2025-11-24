# src/agents.py
from crewai import Agent
from .tools import web_search_tool, markdown_formatter, text_chunker, paper_ranker
from .config import LOCAL_LLM

# Controller Agent
controller_agent = Agent(
    role="Literature Review Orchestrator",
    goal="Coordinate agents and tools to produce a high-quality literature review.",
    backstory=(
        "You are a senior research project manager, skilled at orchestrating search, "
        "analysis, and summarization to support literature reviews."
    ),
    verbose=True,
    allow_delegation=True,
    tools=[],  # Orchestrator delegates; no direct tools
    llm=LOCAL_LLM,     # ⬅️ runs on local Ollama
)

# Search & Retrieval Agent
search_agent = Agent(
    role="Research Search Specialist",
    goal=(
        "Find the most relevant and credible academic sources for the given topic. "
        "Prefer arXiv, PubMed, IEEE, ACM, and reputable journals."
    ),
    backstory=(
        "You are an expert at academic web search and can turn a topic into strong queries. "
        "You return structured lists of papers with titles, urls, snippets, and years."
    ),
    verbose=True,
    allow_delegation=False,
    tools=[web_search_tool],
    llm=LOCAL_LLM,     # ⬅️ local model drives reasoning + tool use
)

# Analysis & Summarization Agent
analysis_agent = Agent(
    role="Research Analyst",
    goal=(
        "Analyze papers and synthesize a clear, structured literature review. "
        "Highlight contributions, methods, and limitations."
    ),
    backstory=(
        "You read research papers and produce concise summaries and high-level synthesis, "
        "including citations and comparisons between works."
    ),
    verbose=True,
    allow_delegation=False,
    tools=[paper_ranker, markdown_formatter, text_chunker],
    llm=LOCAL_LLM,     # ⬅️ local model
)
