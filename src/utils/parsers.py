"""Data parsing utilities for extracting structured information from agent responses."""
import json
import re
from typing import Dict, Any, List


def parse_company_profile(result: Any) -> Dict[str, Any]:
    """Parse company profile from agent result."""
    try:
        # Try to extract JSON if present
        if isinstance(result, dict):
            output = result.get("output", "")
        else:
            output = str(result)
        
        # Try to find JSON in the output
        json_match = re.search(r'\{[^{}]*"full_name"[^{}]*\}', output, re.DOTALL)
        if json_match:
            try:
                return json.loads(json_match.group())
            except:
                pass
        
        # Fallback: extract key information using regex
        profile = {
            "full_name": _extract_field(output, ["full name", "legal name", "company name"]),
            "industry": _extract_field(output, ["industry", "sector"]),
            "geographic_presence": _extract_field(output, ["geographic", "location", "headquarters"]),
            "products_services": _extract_field(output, ["products", "services", "offerings"]),
            "leadership": _extract_field(output, ["leadership", "management", "ceo", "executives"]),
            "public_private": _extract_field(output, ["public", "private", "listed"]),
            "ticker": _extract_field(output, ["ticker", "symbol", "stock"]),
        }
        
        # Clean up None values
        profile = {k: v for k, v in profile.items() if v}
        
        return profile
    except Exception as e:
        return {"error": f"Failed to parse company profile: {str(e)}", "raw_output": str(result)}


def parse_financial_analysis(result: Any) -> Dict[str, Any]:
    """Parse financial analysis from agent result."""
    try:
        if isinstance(result, dict):
            output = result.get("output", "")
        else:
            output = str(result)
        
        # Try to extract JSON
        json_match = re.search(r'\{[^{}]*"revenue"[^{}]*\}', output, re.DOTALL)
        if json_match:
            try:
                return json.loads(json_match.group())
            except:
                pass
        
        # Extract key financial metrics
        financial_data = {
            "revenue_trends": _extract_field(output, ["revenue", "sales", "top line"]),
            "profitability": _extract_field(output, ["profit", "margin", "earnings"]),
            "balance_sheet": _extract_field(output, ["balance sheet", "debt", "cash", "assets"]),
            "highlights": _extract_field(output, ["highlights", "key metrics", "notable"]),
            "red_flags": _extract_field(output, ["red flags", "concerns", "risks", "warnings"]),
        }
        
        financial_data = {k: v for k, v in financial_data.items() if v}
        
        return financial_data
    except Exception as e:
        return {"error": f"Failed to parse financial analysis: {str(e)}", "raw_output": str(result)}


def parse_news_events(result: Any) -> List[Dict[str, Any]]:
    """Parse news events from agent result."""
    try:
        if isinstance(result, dict):
            output = result.get("output", "")
        else:
            output = str(result)
        
        # Try to extract JSON array
        json_match = re.search(r'\[[^\]]*\{[^}]*\}[^\]]*\]', output, re.DOTALL)
        if json_match:
            try:
                return json.loads(json_match.group())
            except:
                pass
        
        # Fallback: extract events as list
        events = []
        # Split by common event markers
        event_sections = re.split(r'(?:Event|News|Development|Announcement)[:\-]', output, flags=re.IGNORECASE)
        
        for section in event_sections[1:]:  # Skip first empty section
            event = {
                "description": section.strip()[:500],  # Limit length
                "category": _categorize_event(section),
            }
            events.append(event)
        
        return events[:20]  # Limit to 20 events
    except Exception as e:
        return [{"error": f"Failed to parse news events: {str(e)}", "raw_output": str(result)}]


def parse_sentiment_analysis(result: Any) -> Dict[str, Any]:
    """Parse sentiment analysis from agent result."""
    try:
        if isinstance(result, dict):
            output = result.get("output", "")
        else:
            output = str(result)
        
        # Try to extract JSON
        json_match = re.search(r'\{[^{}]*"customer"[^{}]*\}', output, re.DOTALL)
        if json_match:
            try:
                return json.loads(json_match.group())
            except:
                pass
        
        sentiment_data = {
            "customer_sentiment": _extract_field(output, ["customer", "consumer", "user"]),
            "employee_sentiment": _extract_field(output, ["employee", "workplace", "culture"]),
            "investor_sentiment": _extract_field(output, ["investor", "shareholder", "market"]),
            "overall_sentiment": _extract_field(output, ["overall", "general", "summary"]),
            "themes": _extract_field(output, ["themes", "patterns", "trends"]),
        }
        
        sentiment_data = {k: v for k, v in sentiment_data.items() if v}
        
        return sentiment_data
    except Exception as e:
        return {"error": f"Failed to parse sentiment analysis: {str(e)}", "raw_output": str(result)}


def parse_competitive_analysis(result: Any) -> Dict[str, Any]:
    """Parse competitive analysis from agent result."""
    try:
        if isinstance(result, dict):
            output = result.get("output", "")
        else:
            output = str(result)
        
        # Try to extract JSON
        json_match = re.search(r'\{[^{}]*"competitors"[^{}]*\}', output, re.DOTALL)
        if json_match:
            try:
                return json.loads(json_match.group())
            except:
                pass
        
        competitive_data = {
            "competitors": _extract_field(output, ["competitors", "rivals", "competition"]),
            "market_position": _extract_field(output, ["position", "positioning", "market share"]),
            "competitive_advantages": _extract_field(output, ["advantages", "strengths", "differentiation"]),
            "industry_dynamics": _extract_field(output, ["industry", "market", "sector"]),
        }
        
        competitive_data = {k: v for k, v in competitive_data.items() if v}
        
        return competitive_data
    except Exception as e:
        return {"error": f"Failed to parse competitive analysis: {str(e)}", "raw_output": str(result)}


def _extract_field(text: str, keywords: List[str]) -> str:
    """Extract a field value based on keywords."""
    text_lower = text.lower()
    for keyword in keywords:
        pattern = rf"{keyword}[:\-]?\s*([^\n]+)"
        match = re.search(pattern, text_lower, re.IGNORECASE)
        if match:
            return match.group(1).strip()[:500]  # Limit length
    return ""


def _categorize_event(text: str) -> str:
    """Categorize an event as positive, negative, or neutral."""
    text_lower = text.lower()
    positive_keywords = ["acquisition", "partnership", "launch", "growth", "expansion", "funding", "raise"]
    negative_keywords = ["controversy", "lawsuit", "decline", "layoff", "scandal", "risk", "warning"]
    
    if any(kw in text_lower for kw in positive_keywords):
        return "positive"
    elif any(kw in text_lower for kw in negative_keywords):
        return "negative"
    else:
        return "neutral"

