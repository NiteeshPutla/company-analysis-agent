from langchain_google_genai import ChatGoogleGenerativeAI
from src.graph.state import ResearchState
from src.utils.agents import create_synthesis_chain
import os
import json


def synthesize_insights_node(state: ResearchState) -> ResearchState:
    """Synthesize insights from all research data."""
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        state["warnings"].append("GOOGLE_API_KEY not set for synthesis.")
        return state
    
    llm = ChatGoogleGenerativeAI(
        model="gemini-1.5-pro",
        temperature=0.0,
        google_api_key=api_key
    )

    synthesis_prompt = """You are a senior research analyst synthesizing findings.

    Available data:
    - Company Profile: {company_profile}
    - Financial Data: {financial_data}
    - News Events: {news_events}
    - Sentiment Analysis: {sentiment_data}
    - Competitive Position: {competitive_data}

    Your task:
    1. Connect insights across different data sources.
    2. Identify patterns and contradictions.
       - Do financials match sentiments?
       - Do news events explain financial trends?
       - Are there hidden risks or opportunities?

    3. Surface non-obvious observations:
       - "Despite X, Y is happening because ..."
       - "While media reports Z, underlying data shows ..."

    4. Avoid simply repeating raw information
    5. Provide analytical insights a human analyst would find valuable.

    Generate a structured response with:
    - 5-10 key insights
    - Identified Opportunities (with evidence)
    - Identified risks (with evidence)
    - Overall investment thesis considerations
    
    Format your response as JSON if possible, or clearly structured text.
    """

    synthesis_chain = create_synthesis_chain(llm, synthesis_prompt)

    # Format data for prompt
    company_profile_str = json.dumps(state.get("company_profile", {}), indent=2)
    financial_data_str = json.dumps(state.get("financial_data", {}), indent=2)
    news_events_str = json.dumps(state.get("news_events", []), indent=2)
    sentiment_data_str = json.dumps(state.get("sentiment_data", {}), indent=2)
    competitive_data_str = json.dumps(state.get("competitive_data", {}), indent=2)

    result = synthesis_chain.invoke({
        "company_profile": company_profile_str,
        "financial_data": financial_data_str,
        "news_events": news_events_str,
        "sentiment_data": sentiment_data_str,
        "competitive_data": competitive_data_str
    })

    # Extract content from result
    if hasattr(result, 'content'):
        content = result.content
    else:
        content = str(result)

    # Try to parse as JSON
    try:
        synthesis_dict = json.loads(content)
    except:
        synthesis_dict = {"analysis": content}

    state["synthesis"] = synthesis_dict
    state["insights"] = synthesis_dict.get("key_insights", synthesis_dict.get("analysis", ""))

    return state