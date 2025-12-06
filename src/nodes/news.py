from langchain_google_genai import ChatGoogleGenerativeAI
from src.graph.state import ResearchState
from src.tools import (
    create_web_search_tool,
    create_news_api_tool,
    create_web_scraper_tool
)
from src.utils.agents import create_research_agent
from src.utils.parsers import parse_news_events
import os


def news_research_node(state: ResearchState) -> ResearchState:
    """Research news and events for a company."""
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        state["warnings"].append("GOOGLE_API_KEY not set for news research.")
        return state
    
    llm = ChatGoogleGenerativeAI(
        model="gemini-1.5-pro",
        temperature=0.0,
        google_api_key=api_key
    )

    tools = [
        create_web_search_tool(),
        create_news_api_tool(),
        create_web_scraper_tool()
    ]

    company_name = state["company_profile"].get("full_name", state["company_name"])
    time_horizon = state.get("time_horizon", "last 1 year")

    news_prompt = f"""You are a media analyst tracking {company_name}.

    Tasks:
    1. Search for recent news articles (last {time_horizon})
    2. Identify major events:
       - Acquisitions/mergers
       - Fundraising rounds
       - Strategic Partnerships
       - Product launches
       - Controversies / legal issues
       - Management changes
       - Regulatory actions

    3. Categorize events as:
       - Positive developments
       - Negative developments
       - Neutral / Structural changes

    4. Create chronological timeline
    5. Identify recurring themes

    Prioritize credible sources (major publications, official announcements).
    """

    agent = create_research_agent(llm, tools, news_prompt)

    result = agent.invoke({
        "input": f"Research news and events for {company_name} in the {time_horizon}"
    })

    state["news_events"] = parse_news_events(result)
    state["sources_used"].extend(["news_media", "press_releases"])

    return state
