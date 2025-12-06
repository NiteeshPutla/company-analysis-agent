from langchain_google_genai import ChatGoogleGenerativeAI
from src.graph.state import ResearchState
from src.tools import (
    create_web_search_tool,
    create_market_search_tool
)
from src.utils.agents import create_research_agent
from src.utils.parsers import parse_competitive_analysis
import os


def competitive_analysis_node(state: ResearchState) -> ResearchState:
    """Analyze competitive landscape for a company."""
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        state["warnings"].append("GOOGLE_API_KEY not set for competitive analysis.")
        return state
    
    llm = ChatGoogleGenerativeAI(
        model="gemini-1.5-pro",
        temperature=0.0,
        google_api_key=api_key
    )

    tools = [
        create_web_search_tool(),
        create_market_search_tool()
    ]

    company_name = state["company_profile"].get("full_name", state["company_name"])
    industry = state["company_profile"].get("industry", "")
    competitors = state["company_profile"].get("competitors", [])

    competitive_prompt = f"""You are a market analyst studying {company_name}.

    Tasks:
    1. Identify top 5-10 competitors
    2. Understand market positioning
    3. Analyze:
       - Market share trends
       - Industry growth dynamics
       - Competitive advantages / Disadvantages
       - Differentiation factors
       - Barriers to entry
       - Disruptive threats

    4. Industry context:
       - Overall Industry health
       - Growth trends
       - Regulatory environment
       - Technology shifts

    Provide comparative analysis with context.
    Industry: {industry}
    Known competitors: {', '.join(competitors) if competitors else 'None identified yet'}
    """

    agent = create_research_agent(llm, tools, competitive_prompt)

    result = agent.invoke({
        "input": f"Analyze competitive landscape for {company_name} in the {industry} industry"
    })

    state["competitive_data"] = parse_competitive_analysis(result)
    state["sources_used"].append("market_research")

    return state
