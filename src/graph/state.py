from typing import List, Dict, Any, Annotated, TypedDict
import operator


class ResearchState(TypedDict):
    # Input 
    company_name: str
    geographic_focus: str
    industry_focus: str
    time_horizon: str

    # Company Profile
    company_profile: Dict[str, Any]
    company_verified: bool

    # Research Data
    financial_data: Dict[str, Any]
    news_events: List[Dict[str, Any]]
    sentiment_data: Dict[str, Any]
    competitive_data: Dict[str, Any]

    # Analysis
    synthesis: Dict[str, Any]
    insights: Dict[str, Any]

    # Metadata
    sources_used: Annotated[List[str], operator.add]
    research_depth: str
    warnings: Annotated[List[str], operator.add]

    # Output 
    final_report: str
