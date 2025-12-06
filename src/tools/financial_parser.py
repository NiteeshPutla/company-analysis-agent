"""Financial data parser tool for extracting structured information from financial documents."""
from langchain.tools import Tool
import re
from typing import Dict, Any


def _parse_financial_data(text: str) -> str:
    """Parse financial data from text and extract key metrics."""
    # Look for common financial patterns
    patterns = {
        "revenue": [
            r"revenue[:\s]*\$?([\d,]+\.?\d*)\s*(?:million|billion|M|B)?",
            r"total\s+revenue[:\s]*\$?([\d,]+\.?\d*)\s*(?:million|billion|M|B)?",
            r"net\s+sales[:\s]*\$?([\d,]+\.?\d*)\s*(?:million|billion|M|B)?",
        ],
        "net_income": [
            r"net\s+income[:\s]*\$?([\d,]+\.?\d*)\s*(?:million|billion|M|B)?",
            r"profit[:\s]*\$?([\d,]+\.?\d*)\s*(?:million|billion|M|B)?",
        ],
        "operating_margin": [
            r"operating\s+margin[:\s]*([\d,]+\.?\d*)%?",
            r"operating\s+profit\s+margin[:\s]*([\d,]+\.?\d*)%?",
        ],
        "debt": [
            r"total\s+debt[:\s]*\$?([\d,]+\.?\d*)\s*(?:million|billion|M|B)?",
            r"long.term\s+debt[:\s]*\$?([\d,]+\.?\d*)\s*(?:million|billion|M|B)?",
        ],
        "cash": [
            r"cash\s+and\s+cash\s+equivalents[:\s]*\$?([\d,]+\.?\d*)\s*(?:million|billion|M|B)?",
            r"cash[:\s]*\$?([\d,]+\.?\d*)\s*(?:million|billion|M|B)?",
        ],
    }
    
    extracted = {}
    for key, pattern_list in patterns.items():
        for pattern in pattern_list:
            matches = re.findall(pattern, text, re.IGNORECASE)
            if matches:
                extracted[key] = matches[-1]  # Take the last match (most recent)
                break
    
    if extracted:
        result = "Extracted Financial Metrics:\n"
        for key, value in extracted.items():
            result += f"{key.replace('_', ' ').title()}: {value}\n"
        return result + "\nFull text available for detailed analysis."
    else:
        return "No standard financial metrics found. Full text available for manual analysis."


def create_financial_parser_tool() -> Tool:
    """Create a tool for parsing financial data from documents."""
    return Tool(
        name="financial_parser",
        description="Parse and extract financial metrics (revenue, profit, margins, debt, cash) from financial documents or text. Input should be financial document text.",
        func=_parse_financial_data
    )

