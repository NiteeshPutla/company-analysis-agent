from langchain_google_genai import ChatGoogleGenerativeAI
from src.graph.state import ResearchState
from src.utils.agents import create_report_chain
import os
import json


def generate_report_node(state: ResearchState) -> ResearchState:
    """Generate the final research report."""
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        state["warnings"].append("GOOGLE_API_KEY not set for report generation.")
        state["final_report"] = "Error: API key not configured."
        return state
    
    llm = ChatGoogleGenerativeAI(
        model="gemini-1.5-pro",
        temperature=0.2,
        google_api_key=api_key
    )

    time_horizon = state.get("time_horizon", "last 1 year")
    sources_used = list(set(state.get("sources_used", [])))

    report_prompt = """You are generating a professional investment research report.

    Structure the report with these sections:

    1. EXECUTIVE SUMMARY (2-3 paragraphs)
       - Company overview
       - Key findings
       - Investment highlights
    2. COMPANY OVERVIEW
       - Business description
       - Industry / sector
       - Geographic presence
       - Key products / services 
       - Management team

    3. BUSINESS & INDUSTRY ANALYSIS
       - Market position
       - Competitive landscape
       - Industry dynamics
       - Growth drivers

    4. FINANCIAL HIGHLIGHTS
       - Revenue trends
       - Profitability analysis
       - Balance sheet health
       - Key Metrics
       - Notable Developments

    5. KEY NEWS & EVENTS (Last {time_horizon})
       - Chronological timeline
       - Major developments
       - Strategic initiatives

    6. PUBLIC & SOCIAL SENTIMENT
       - Customer perception
       - Employee sentiment
       - Investor view
       - Brand health
    
    7. OPPORTUNITIES & RISKS
        - Growth Opportunities
        - Risk factors
        - Uncertainties

    8. KEY OBSERVATIONS / ANALYST NOTES
        - Cross-domain insights
        - Non-obvious patterns
        - Contradictions explained
        - Investment considerations

    9. SOURCES & METHODOLOGY 
       - Data sources used: {sources_used} 
       - Research approach
       - Limitations
    
    Use professional tone. Be concise but thorough.
    Format in clean Markdown.

    Data available:
    Company Profile: {company_profile}
    Financial Data: {financial_data}
    News Events: {news_events}
    Sentiment Data: {sentiment_data}
    Competitive Data: {competitive_data}
    Synthesis & Insights: {synthesis}
    """

    report_chain = create_report_chain(llm, report_prompt)

    # Format data for prompt
    company_profile_str = json.dumps(state.get("company_profile", {}), indent=2)
    financial_data_str = json.dumps(state.get("financial_data", {}), indent=2)
    news_events_str = json.dumps(state.get("news_events", []), indent=2)
    sentiment_data_str = json.dumps(state.get("sentiment_data", {}), indent=2)
    competitive_data_str = json.dumps(state.get("competitive_data", {}), indent=2)
    synthesis_str = json.dumps(state.get("synthesis", {}), indent=2)

    result = report_chain.invoke({
        "company_profile": company_profile_str,
        "financial_data": financial_data_str,
        "news_events": news_events_str,
        "sentiment_data": sentiment_data_str,
        "competitive_data": competitive_data_str,
        "synthesis": synthesis_str,
        "sources_used": ", ".join(sources_used),
        "time_horizon": time_horizon
    })

    # Extract content from result
    if hasattr(result, 'content'):
        report = result.content
    else:
        report = str(result)

    state["final_report"] = report

    return state