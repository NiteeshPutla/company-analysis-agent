from langchain_google_genai import ChatGoogleGenerativeAI
from src.graph.state import ResearchState
from src.tools import (
    create_web_search_tool,
    create_social_search_tool,
    create_review_scraper_tool
)
from src.utils.agents import create_research_agent
from src.utils.parsers import parse_sentiment_analysis
import os


def sentiment_analysis_node(state: ResearchState) -> ResearchState:
    """Analyze sentiment for a company."""
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        state["warnings"].append("GOOGLE_API_KEY not set for sentiment analysis.")
        return state
    
    llm = ChatGoogleGenerativeAI(
        model="gemini-1.5-pro",
        temperature=0.0,
        google_api_key=api_key
    )

    tools = [
        create_web_search_tool(),
        create_social_search_tool(),
        create_review_scraper_tool()
    ]

    company_name = state["company_profile"].get("full_name", state["company_name"])
    industry = state["company_profile"].get("industry", "")

    sentiment_prompt = f"""You are a sentiment analyst for {company_name}.

    Tasks:
    1. Search social media discussions (Reddit/ Twitter/X)
    2. Find employee reviews (Glassdoor, Indeed)
    3. Locate customer reviews and forums
    4. Find analyst/expert commentary

    Analyze:
    - Customer sentiment (product/service quality)
    - Employee sentiment (workplace culture, management)
    - Investor perception (social discussions, forums)
    - Overall brand perception

    Distinguish signal from noise:
    - Identify recurring themes (mentioned by multiple sources)
    - Note outlier opinions vs consensus
    - Flag potential astroturfing or coordinated campaigns

    Provide qualitative assessment with supporting evidence.
    Industry: {industry}
    """

    agent = create_research_agent(llm, tools, sentiment_prompt)

    result = agent.invoke({
        "input": f"Analyze sentiment for {company_name} in the {industry} industry"
    })

    state["sentiment_data"] = parse_sentiment_analysis(result)
    state["sources_used"].extend(["social_media", "review_sites"])

    return state
 