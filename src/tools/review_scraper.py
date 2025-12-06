"""Review scraper tool for finding employee and customer reviews."""
from langchain.tools import Tool
from langchain_community.utilities import DuckDuckGoSearchAPIWrapper


def _search_reviews(company_name: str, review_type: str = "all") -> str:
    """Search for reviews about a company."""
    try:
        search = DuckDuckGoSearchAPIWrapper()
        
        # Build query based on review type
        if review_type.lower() == "employee":
            query = f"{company_name} glassdoor OR indeed employee reviews"
        elif review_type.lower() == "customer":
            query = f"{company_name} customer reviews OR trustpilot OR yelp"
        else:
            query = f"{company_name} reviews glassdoor OR indeed OR trustpilot OR yelp"
        
        results = search.run(query)
        return results
    except Exception as e:
        return f"Error searching for reviews: {str(e)}"


def create_review_scraper_tool() -> Tool:
    """Create a tool for searching employee and customer reviews."""
    def review_tool(input_str: str) -> str:
        """Search for reviews.
        
        Input format: "company: <company_name> | type: <employee|customer|all>"
        Or just a company name.
        """
        if "|" in input_str:
            parts = input_str.split("|")
            company = parts[0].replace("company:", "").strip()
            review_type = parts[1].replace("type:", "").strip() if len(parts) > 1 else "all"
        else:
            company = input_str
            review_type = "all"
        
        return _search_reviews(company, review_type)
    
    return Tool(
        name="review_scraper",
        description="Search for employee reviews (Glassdoor, Indeed) and customer reviews (Trustpilot, Yelp) about companies. Input should be a company name.",
        func=review_tool
    )

