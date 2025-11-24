# LitReview Copilot  
### Agentic AI Literature Review Assistant (CrewAI + Ollama)

LitReview Copilot is a multi-agent AI system that generates structured mini literature reviews from any research topic. It uses CrewAI for orchestration, a local LLM via Ollama for inference, and a custom ranking tool to identify the most relevant academic papers.

This project fulfills assignment requirements including:  
- Controller agent  
- Specialized agents  
- Three built-in tools  
- One custom tool  
- Workflow orchestration  
- Memory and RL-style feedback system

---

## Features

- End-to-end literature review generation  
- Multi-agent system with Controller, Search Agent, and Analysis Agent  
- Local LLM execution through Ollama  
- Custom tool for scoring and ranking research papers  
- Built-in tools: web search, text chunker, markdown formatter  
- Simple reinforcement-learning style improvement  

---

## Project Structure

```
litreview-copilot/
│
├─ README.md
├─ requirements.txt
├─ .env
│
├─ src/
│   ├─ __init__.py
│   ├─ config.py
│   ├─ tools.py
│   ├─ agents.py
│   ├─ crew_setup.py
│   ├─ run.py
│   └─ evaluation.py
│
└─ data/
    └─ feedback.json
```

---

## Installation

### 1. Clone the Repository

```
git clone <your-repo-url>
cd litreview-copilot
```

### 2. Create a Virtual Environment (recommended)

```
python -m venv .litreviewenv
```

Activate it:

Windows:
```
.litreviewenv\Scripts\activate
```

Mac/Linux:
```
source .litreviewenv/bin/activate
```

### 3. Install Dependencies

```
pip install -r requirements.txt
```

### 4. Install Ollama

Download from https://ollama.com/

After installation:

```
ollama serve
```

Then pull a model:

```
ollama pull llama3.2
```

---

## Environment Variables

Create a `.env` file in the project root:

```
TAVILY_API_KEY=your_tavily_key_here
OLLAMA_MODEL=ollama/llama3.2
OLLAMA_BASE_URL=http://localhost:11434
```

---

## Running the System

From the project root:

```
python -m src.run "Your research topic here"
```

Example:

```
python -m src.run "LLMs in healthcare diagnostics"
```

---

## How It Works

### 1. Controller Agent  
Manages workflow, handles fallbacks, and ensures search → ranking → summarization order.

### 2. Search Agent  
Uses TavilySearchTool to return structured search results.

### 3. Custom PaperRanker Tool  
Scores papers by relevance, recency, and source credibility.

### 4. Analysis Agent  
Summarizes top papers, synthesizes insights, and produces markdown.

---

## Evaluation and Feedback

```
python -m src.evaluation
```

This runs multiple test topics, logs ratings, and adjusts ranking weights.

---

## Configuration

Modify `.env` to change LLM model.  
Modify `PAPER_RANKER_WEIGHTS` in `config.py` to tune ranking.  

---

## Limitations

- Uses web snippets, not full PDFs  
- Basic citation format  
- Simple RL-style feedback  
- Requires internet access for search  

---

## Future Improvements

- PDF retrieval  
- Fact-checking agent  
- Vector database memory  
- Web UI  
- APA/BibTeX export  

---

## Conclusion

LitReview Copilot demonstrates how agentic systems can coordinate multiple agents, tools, and a local LLM to automate early-stage academic research tasks.
