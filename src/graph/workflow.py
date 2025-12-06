from langgraph.graph import StateGraph, START, END
from src.graph.state import ResearchState
from src.nodes.discovery import discovery_node
from src.nodes.finanical import financial_research_node
from src.nodes.news import news_research_node
from src.nodes.sentiment import sentiment_analysis_node
from src.nodes.competitive import competitive_analysis_node
from src.nodes.synthesis import synthesize_insights_node
from src.nodes.report import generate_report_node


def should_continue_research(state: ResearchState) -> str:
    """Check if company was verified and research should continue."""
    if state.get("company_verified", False):
        return "continue"
    return "fail"


def create_research_graph():
    workflow = StateGraph(ResearchState)

    # Add nodes
    workflow.add_node("discover_company", discovery_node)
    workflow.add_node("financial_research", financial_research_node)
    workflow.add_node("news_research", news_research_node)
    workflow.add_node("sentiment_analysis", sentiment_analysis_node)
    workflow.add_node("competitive_analysis", competitive_analysis_node)
    workflow.add_node("synthesis_insights", synthesize_insights_node)
    workflow.add_node("generate_report", generate_report_node)

    # Set entry point
    workflow.add_edge(START, "discover_company")

    # Add edges
    workflow.add_edge("discover_company", "financial_research")
    workflow.add_edge("financial_research", "news_research")
    workflow.add_edge("news_research", "sentiment_analysis")
    workflow.add_edge("sentiment_analysis", "competitive_analysis")
    workflow.add_edge("competitive_analysis", "synthesis_insights")
    workflow.add_edge("synthesis_insights", "generate_report")
    workflow.add_edge("generate_report", END)

    return workflow.compile()