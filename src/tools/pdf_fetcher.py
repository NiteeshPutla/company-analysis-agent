"""PDF fetcher tool for downloading annual reports and financial documents."""
from langchain.tools import Tool
import requests
from io import BytesIO
from PyPDF2 import PdfReader
import re


def _fetch_pdf(url: str) -> str:
    """Fetch and extract text from a PDF document."""
    try:
        response = requests.get(url, timeout=30, headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        response.raise_for_status()
        
        pdf_file = BytesIO(response.content)
        reader = PdfReader(pdf_file)
        
        text_content = []
        for page in reader.pages:
            text_content.append(page.extract_text())
        
        return "\n\n".join(text_content)
    except Exception as e:
        return f"Error fetching PDF from {url}: {str(e)}"


def _find_pdf_urls(company_name: str, document_type: str = "annual report") -> str:
    """Search for PDF URLs related to company documents."""
    try:
        from langchain_community.utilities import DuckDuckGoSearchAPIWrapper
        search = DuckDuckGoSearchAPIWrapper()
        query = f"{company_name} {document_type} PDF filetype:pdf"
        results = search.run(query)
        return results
    except Exception as e:
        return f"Error searching for PDFs: {str(e)}"


def create_pdf_fetcher_tool() -> Tool:
    """Create a tool for fetching and extracting PDF documents."""
    def pdf_tool(input_str: str) -> str:
        """Fetch PDF from URL or search for PDFs.
        
        Input format:
        - "fetch: <url>" to fetch a specific PDF
        - "search: <company_name> <document_type>" to search for PDFs
        """
        if input_str.startswith("fetch:"):
            url = input_str.replace("fetch:", "").strip()
            return _fetch_pdf(url)
        elif input_str.startswith("search:"):
            parts = input_str.replace("search:", "").strip().split(" ", 1)
            company = parts[0] if parts else ""
            doc_type = parts[1] if len(parts) > 1 else "annual report"
            return _find_pdf_urls(company, doc_type)
        else:
            # Try as URL first
            if input_str.startswith("http"):
                return _fetch_pdf(input_str)
            else:
                return _find_pdf_urls(input_str)
    
    return Tool(
        name="pdf_fetcher",
        description="Fetch and extract text from PDF documents (annual reports, 10-K filings, etc.). Input can be a URL or search query.",
        func=pdf_tool
    )

