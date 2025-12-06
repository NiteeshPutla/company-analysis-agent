"""News API tool for fetching recent news articles."""
from langchain.tools import Tool
from langchain_community.utilities import DuckDuckGoSearchAPIWrapper
from datetime import datetime, timedelta


def _search_news(query: str, time_horizon: str = "last 1 year") -> str:
    """Search for news articles about a company."""
    try:
        search = DuckDuckGoSearchAPIWrapper()
        # Add time constraint to query
        if "last" in time_horizon.lower():
            query_with_time = f"{query} {time_horizon}"
        else:
            query_with_time = query
        
        results = search.run(query_with_time)
        return results
    except Exception as e:
        return f"Error searching for news: {str(e)}"


def create_news_api_tool() -> Tool:
    """Create a tool for searching news articles."""
    def news_tool(input_str: str) -> str:
        """Search for news articles.
        
        Input format: "query: <search_query> | time: <time_horizon>"
        Or just a search query string.
        """
        if "|" in input_str:
            parts = input_str.split("|")
            query = parts[0].replace("query:", "").strip()
            time_horizon = parts[1].replace("time:", "").strip() if len(parts) > 1 else "last 1 year"
        else:
            query = input_str
            time_horizon = "last 1 year"
        
        return _search_news(query, time_horizon)
    
    return Tool(
        name="news_search",
        description="Search for recent news articles about companies, events, acquisitions, etc. Input should be a search query.",
        func=news_tool
    )

