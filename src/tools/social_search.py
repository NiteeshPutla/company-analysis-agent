"""Social media search tool for finding discussions on Reddit, Twitter/X, etc."""
from langchain.tools import Tool
from langchain_community.utilities import DuckDuckGoSearchAPIWrapper


def _search_social_media(query: str, platform: str = "all") -> str:
    """Search for social media discussions."""
    try:
        search = DuckDuckGoSearchAPIWrapper()
        
        # Add platform-specific search terms
        if platform.lower() == "reddit":
            query = f"site:reddit.com {query}"
        elif platform.lower() in ["twitter", "x"]:
            query = f"site:twitter.com OR site:x.com {query}"
        elif platform.lower() == "all":
            # Search for social media mentions
            query = f"{query} (reddit OR twitter OR x.com)"
        
        results = search.run(query)
        return results
    except Exception as e:
        return f"Error searching social media: {str(e)}"


def create_social_search_tool() -> Tool:
    """Create a tool for searching social media platforms."""
    def social_tool(input_str: str) -> str:
        """Search social media.
        
        Input format: "query: <search_query> | platform: <reddit|twitter|all>"
        Or just a search query string.
        """
        if "|" in input_str:
            parts = input_str.split("|")
            query = parts[0].replace("query:", "").strip()
            platform = parts[1].replace("platform:", "").strip() if len(parts) > 1 else "all"
        else:
            query = input_str
            platform = "all"
        
        return _search_social_media(query, platform)
    
    return Tool(
        name="social_search",
        description="Search social media platforms (Reddit, Twitter/X) for discussions about companies. Input should be a search query.",
        func=social_tool
    )

