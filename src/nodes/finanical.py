from langchain_google_genai import ChatGoogleGenerativeAI
from src.graph.state import ResearchState
from src.tools import (
    create_web_search_tool,
    create_pdf_fetcher_tool,
    create_financial_parser_tool
)
from src.utils.agents import create_research_agent
from src.utils.parsers import parse_financial_analysis
import os


def financial_research_node(state: ResearchState) -> ResearchState:
    """Research financial data for a company."""
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        state["warnings"].append("GOOGLE_API_KEY not set for financial research.")
        return state
    
    llm = ChatGoogleGenerativeAI(
        model="gemini-1.5-pro",
        temperature=0.0,
        google_api_key=api_key
    )

    tools = [
        create_web_search_tool(),
        create_pdf_fetcher_tool(),
        create_financial_parser_tool()
    ]

    company_name = state["company_profile"].get("full_name", state["company_name"])
    ticker = state["company_profile"].get("ticker", "")
    time_horizon = state.get("time_horizon", "last 1 year")

    financial_prompt = f"""You are a financial analyst researching {company_name}.

    Tasks:
    1. Find and download recent annual reports (10-K, annual report PDFs)
    2. Locate quarterly earning reports
    3. Find investor presentations

    Extract and analyze:
    - Revenue trends (last 3 years)
    - Profitability metrics (operating margin, net margin)
    - Balance sheet health (debt levels, cash position)
    - Key financial highlights
    - Red flags or concerns

    Focus on trends and interpretation, not exact precision.

    Time horizon: {time_horizon}
    Ticker: {ticker if ticker else 'Not available'}
    """

    agent = create_research_agent(llm, tools, financial_prompt)

    result = agent.invoke({
        "input": f"Research financial data for {company_name}. Ticker: {ticker}. Time horizon: {time_horizon}"
    })

    state["financial_data"] = parse_financial_analysis(result)
    state["sources_used"].extend(["annual_reports", "investor_relations"])

    return state