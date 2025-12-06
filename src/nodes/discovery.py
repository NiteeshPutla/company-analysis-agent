from langchain_google_genai import ChatGoogleGenerativeAI
from src.graph.state import ResearchState
from src.tools import create_web_search_tool
from src.utils.agents import create_research_agent
from src.utils.parsers import parse_company_profile
import os


def discovery_node(state: ResearchState) -> ResearchState:
    """Discover and profile a company."""
    # Initialize Gemini LLM
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        state["warnings"].append("GOOGLE_API_KEY not set. Please set it in your environment.")
        state["company_verified"] = False
        return state
    
    llm = ChatGoogleGenerativeAI(
        model="gemini-1.5-pro",
        temperature=0.0,
        google_api_key=api_key
    )

    web_search_tool = create_web_search_tool()
    tools = [web_search_tool]

    company_name = state['company_name']
    geographic_focus = state.get('geographic_focus', 'global')
    industry_focus = state.get('industry_focus', 'any')
    
    discovery_prompt = f"""You are a company research specialist. 

    Given Company Name: {company_name}
    Geographic Focus: {geographic_focus}
    Industry Focus: {industry_focus}

    Your tasks:
    1. Search for the official company website.
    2. Identify the correct company (handle name ambiguity).
    3. Extract basic profile information:
        - Full legal name
        - Industry/sector
        - Geographic presence
        - Key products/services
        - Leadership team
        - Public/Private status
        - Stock ticker (if public)

    Use multiple searches to verify information.
    Return structured data in JSON format if possible, or clearly formatted text."""

    agent = create_research_agent(llm, tools, discovery_prompt)

    result = agent.invoke({
        "input": f"Research and profile the company: {company_name}"
    })

    state["company_profile"] = parse_company_profile(result)
    state["company_verified"] = bool(state["company_profile"].get("full_name"))
    state["sources_used"].append("web_search")
    
    return state