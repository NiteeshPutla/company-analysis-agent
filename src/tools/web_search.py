"""Web search tool for finding information about companies."""
from langchain.tools import Tool
from langchain_community.utilities import DuckDuckGoSearchAPIWrapper
import os


def _web_search(query: str) -> str:
    """Perform a web search and return results."""
    try:
        search = DuckDuckGoSearchAPIWrapper()
        results = search.run(query)
        return results
    except Exception as e:
        return f"Error performing web search: {str(e)}"


def create_web_search_tool() -> Tool:
    """Create a web search tool for research."""
    return Tool(
        name="web_search",
        description="Search the web for information about companies, news, financial data, etc. Input should be a search query string.",
        func=_web_search
    )

