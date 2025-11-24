# src/tools.py
from crewai_tools import tool, TavilySearchTool
from typing import List, Dict, Any
from urllib.parse import urlparse
from .config import PAPER_RANKER_WEIGHTS, TAVILY_API_KEY

# --- Built-in Tool 1: Web Search (Tavily) ---

web_search_tool = TavilySearchTool(
    max_results=10,
    include_answer=True,
    include_raw_content=False,
    api_key=TAVILY_API_KEY or None,

)

# --- Built-in Tool 2: Markdown Formatter ---

@tool
def markdown_formatter(structured_data: Dict[str, Any]) -> str:
    """
    Format structured literature review data into markdown.

    Args:
        structured_data: {
          "topic": str,
          "papers": [ { "title":..., "summary":..., "citation":... }, ...],
          "synthesis": str
        }

    Returns:
        markdown string suitable to show to the user.
    """
    topic = structured_data.get("topic", "Literature Review")
    papers = structured_data.get("papers", [])
    synthesis = structured_data.get("synthesis", "")

    md = [f"# Literature Review on {topic}\n"]
    md.append("## Overall Synthesis\n")
    md.append(synthesis + "\n")

    md.append("## Individual Papers\n")
    for i, p in enumerate(papers, 1):
        md.append(f"### {i}. {p.get('title','Untitled')}\n")
        if p.get("citation"):
            md.append(p["citation"] + "\n")
        md.append(p.get("summary", "") + "\n")

    return "\n".join(md)


# --- Built-in Tool 3: Simple Text Chunker (data processing) ---

@tool
def text_chunker(text: str, max_chars: int = 4000) -> List[str]:
    """
    Simple text processing tool that splits long text into chunks.

    Args:
        text: long input text
        max_chars: max characters per chunk

    Returns:
        List of chunks.
    """
    chunks = []
    current = 0
    while current < len(text):
        chunks.append(text[current: current + max_chars])
        current += max_chars
    return chunks


# --- Custom Tool: Paper Ranker ---

@tool
def paper_ranker(query: str, papers: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Custom tool: rank papers by relevance, recency, and source quality.

    Args:
        query: user research topic or question.
        papers: list of {title, url, snippet, year?, source?}

    Returns:
        List of papers with 'score' added, sorted descending.
    """
    if not papers:
        raise ValueError("No papers provided to rank.")

    query_lower = query.lower()
    best_domains = {"acm.org", "ieee.org", "arxiv.org", "nih.gov", "nature.com", "springer.com"}

    w_rel = PAPER_RANKER_WEIGHTS["relevance"]
    w_rec = PAPER_RANKER_WEIGHTS["recency"]
    w_src = PAPER_RANKER_WEIGHTS["source"]

    def relevance_score(p):
        text = (p.get("title", "") + " " + p.get("snippet", "")).lower()
        if not text:
            return 0.0
        matches = sum(1 for word in query_lower.split() if word in text)
        return min(1.0, matches / max(1, len(query_lower.split())))

    def recency_score(p):
        year = p.get("year")
        if not isinstance(year, int):
            return 0.5
        # clamp between 2015 and 2025 → 0 to 1
        return min(1.0, max(0.0, (year - 2015) / 10.0))

    def source_score(p):
        url = p.get("url", "")
        try:
            domain = urlparse(url).netloc
        except Exception:
            return 0.5
        return 1.0 if any(d in domain for d in best_domains) else 0.5

    ranked = []
    for p in papers:
        rel = relevance_score(p)
        rec = recency_score(p)
        src = source_score(p)
        score = w_rel * rel + w_rec * rec + w_src * src
        p_copy = dict(p)
        p_copy["score"] = round(score, 3)
        p_copy["reason"] = (
            f"rel={rel:.2f}, rec={rec:.2f}, src={src:.2f} "
            f"→ score={score:.3f}"
        )
        ranked.append(p_copy)

    ranked.sort(key=lambda x: x["score"], reverse=True)
    return ranked
