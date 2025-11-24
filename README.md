# LitReview Copilot (Agentic Research Assistant)

This project implements a **multi-agent, tool-augmented research assistant** using **CrewAI**.  
The system performs literature-style research on a given topic:

1. Searches for relevant academic sources on the web  
2. Ranks them using a **custom PaperRanker tool**  
3. Analyzes and summarizes the top papers  
4. Produces a **structured markdown literature review**

---

## Features

- **Controller agent** that orchestrates the workflow and handles fallbacks  
- **Two specialized agents**:
  - Search & Retrieval Agent
  - Analysis & Summarization Agent
- **3+ built-in tools**:
  - Web search tool
  - Text processing / summarization via LLM
  - Markdown formatting tool
- **Custom tool**:
  - `paper_ranker` – ranks papers by relevance, recency, and source quality
- Simple **feedback + RL-style adaptation** by adjusting ranking weights

---

## Setup

### 1. Clone & Install

```bash
git clone <your-repo-url>.git
cd litreview-copilot
pip install -r requirements.txt
