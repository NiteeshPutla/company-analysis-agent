"""Web scraper tool for extracting content from web pages."""
from langchain.tools import Tool
import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse


def _scrape_web_page(url: str) -> str:
    """Scrape text content from a web page."""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, timeout=30, headers=headers)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Remove script and style elements
        for script in soup(["script", "style", "nav", "footer", "header"]):
            script.decompose()
        
        # Get text
        text = soup.get_text()
        
        # Clean up whitespace
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        text = ' '.join(chunk for chunk in chunks if chunk)
        
        # Limit to first 10000 characters to avoid token limits
        return text[:10000] if len(text) > 10000 else text
    except Exception as e:
        return f"Error scraping {url}: {str(e)}"


def create_web_scraper_tool() -> Tool:
    """Create a tool for scraping web pages."""
    return Tool(
        name="web_scraper",
        description="Scrape and extract text content from a web page URL. Input should be a valid URL.",
        func=_scrape_web_page
    )

