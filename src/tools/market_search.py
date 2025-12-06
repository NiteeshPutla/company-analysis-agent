"""Market research tool for finding competitive and industry information."""
from langchain.tools import Tool
from langchain_community.utilities import DuckDuckGoSearchAPIWrapper


def _search_market_info(query: str) -> str:
    """Search for market and competitive information."""
    try:
        search = DuckDuckGoSearchAPIWrapper()
        # Add market research context
        enhanced_query = f"{query} market share OR competitive analysis OR industry report"
        results = search.run(enhanced_query)
        return results
    except Exception as e:
        return f"Error searching market information: {str(e)}"


def create_market_search_tool() -> Tool:
    """Create a tool for searching market and competitive information."""
    return Tool(
        name="market_search",
        description="Search for market research, competitive analysis, industry reports, and market share information. Input should be a search query.",
        func=_search_market_info
    )

