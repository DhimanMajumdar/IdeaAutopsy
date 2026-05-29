from duckduckgo_search import DDGS

def web_search(query: str, max_results: int = 4) -> str:
    """Runs a DuckDuckGo search and returns a compiled summary of titles, snippets, and links."""
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=max_results))
            if not results:
                return "No search results found."
            
            search_summary = []
            for r in results:
                title = r.get("title", "")
                snippet = r.get("body", "")
                link = r.get("href", "")
                search_summary.append(f"- {title}: {snippet} ({link})")
            return "\n".join(search_summary)
    except Exception as e:
        return f"Error conducting web research: {str(e)}"
