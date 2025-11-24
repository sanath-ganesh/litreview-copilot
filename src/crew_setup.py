# src/crew_setup.py
from crewai import Task, Crew
from .agents import controller_agent, search_agent, analysis_agent
from .config import LOCAL_LLM

# Task 1: Search
search_task = Task(
    description=(
        "Given the topic: '{{topic}}', perform web search to find at least 5 and at most 15 "
        "relevant academic papers or articles. Use the web search tool.\n\n"
        "Return a Python-style list named 'papers' containing dictionaries with keys:\n"
        "  - title (str)\n"
        "  - url (str)\n"
        "  - snippet (str)\n"
        "  - year (int, if available, otherwise omit)\n"
    ),
    agent=search_agent,
    expected_output="A variable named 'papers' as described."
)

# Task 2: Analysis & Summarization
analysis_task = Task(
    description=(
        "You are given the topic '{{topic}}' and a list 'papers' from the search_task.\n\n"
        "1. Call the `paper_ranker` tool with the topic and papers to obtain ranked papers.\n"
        "2. Focus on the top 5 ranked papers.\n"
        "3. For each of these, create a concise summary including:\n"
        "   - research question\n"
        "   - methods\n"
        "   - key results\n"
        "   - limitations\n"
        "4. Create an overall synthesis comparing the works.\n"
        "5. Call `markdown_formatter` with a structure:\n"
        "   { 'topic': topic, 'papers': [...], 'synthesis': '...' }\n"
        "   where each paper has 'title', 'summary', and 'citation'.\n\n"
        "Return the final markdown string."
    ),
    agent=analysis_agent,
    expected_output="A markdown-formatted literature review."
)

# Task 3: Controller / Orchestration
controller_task = Task(
    description=(
        "You are the controller.\n"
        "1. Ensure the search_task runs first to populate 'papers'.\n"
        "   - If fewer than 3 papers are found, adjust the query (broaden it) and repeat once.\n"
        "2. Then ensure analysis_task runs using the 'papers' list.\n"
        "3. Handle errors gracefully: if tools fail, provide the best partial result you can.\n"
        "4. Finally, return the markdown literature review from analysis_task as your answer."
    ),
    agent=controller_agent,
    expected_output="A markdown literature review string."
)

crew = Crew(
    agents=[controller_agent, search_agent, analysis_agent],
    tasks=[controller_task, search_task, analysis_task],
    llm=LOCAL_LLM,   # ⬅️ default LLM for any future tasks/agents
    verbose=True
)
