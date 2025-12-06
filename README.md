# Company Analysis Agent

A Deep Research Agent that autonomously gathers, analyzes, and synthesizes publicly available information about companies to generate comprehensive investment research reports.

## Overview

This is a Proof of Concept (POC) implementation that demonstrates:
- **Research depth**: Comprehensive data gathering from multiple sources
- **Structured thinking**: Organized workflow with clear data flow
- **Judgment in source selection**: Prioritizes credible sources
- **Clear synthesis**: Transforms unstructured information into structured insights
- **Cross-domain reasoning**: Connects insights across financials, news, sentiment, and competitive analysis

## Features

The agent performs the following research tasks:

1. **Company Discovery & Profiling**
   - Identifies the correct company (handles name ambiguity)
   - Extracts business description, industry, geographic presence
   - Identifies key products/services and management team
   - Determines public/private status and stock ticker

2. **Financial & Regulatory Research**
   - Fetches annual reports (10-K, annual report PDFs)
   - Locates quarterly earnings reports
   - Finds investor presentations
   - Analyzes revenue trends, profitability, balance sheet health

3. **News & Media Intelligence**
   - Searches recent and historical news
   - Identifies major corporate events (acquisitions, fundraises, partnerships)
   - Categorizes events as positive/negative/neutral
   - Creates chronological timeline

4. **Social & Public Sentiment Analysis**
   - Analyzes social media discussions (Reddit, Twitter/X)
   - Reviews employee feedback (Glassdoor, Indeed)
   - Examines customer reviews
   - Distinguishes signal from noise

5. **Market & Competitive Context**
   - Identifies key competitors
   - Analyzes market positioning
   - Understands industry dynamics
   - Highlights competitive advantages/disadvantages

6. **Insight Synthesis**
   - Connects insights across all data sources
   - Surfaces non-obvious observations
   - Identifies contradictions and explains them
   - Generates actionable investment insights

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd company-analysis-agent
```

2. Install dependencies:
```bash
pip install -e .
```

3. Set up your Google API key:
```bash
export GOOGLE_API_KEY="your-google-api-key-here"
```

Or on Windows:
```powershell
$env:GOOGLE_API_KEY="your-google-api-key-here"
```

## Usage

### Basic Usage

Run the agent with a company name:

```bash
python main.py
```

The agent will prompt you for a company name, or you can set it via environment variable:

```bash
export COMPANY_NAME="Apple Inc"
python main.py
```

### Optional Configuration

You can customize the research scope with environment variables:

```bash
export COMPANY_NAME="Apple Inc"
export GEOGRAPHIC_FOCUS="global"  # or "US", "Europe", etc.
export INDUSTRY_FOCUS="technology"  # or "any"
export TIME_HORIZON="last 1 year"  # or "last 6 months", etc.
python main.py
```

## Output

The agent generates a comprehensive research report in Markdown format, saved as:
```
research_report_<CompanyName>_<Timestamp>.md
```

The report includes:
1. Executive Summary
2. Company Overview
3. Business & Industry Analysis
4. Financial Highlights
5. Key News & Events
6. Public & Social Sentiment
7. Opportunities & Risks
8. Key Observations / Analyst Notes
9. Sources & Methodology

## Architecture

The agent uses LangGraph to orchestrate a multi-step research workflow:

```
START → Discovery → Financial Research → News Research → 
Sentiment Analysis → Competitive Analysis → Synthesis → Report Generation → END
```

Each node in the workflow:
- Uses Google Gemini for reasoning and analysis
- Has access to specialized tools (web search, PDF fetcher, etc.)
- Processes and structures data
- Passes results to the next node

## Tools

The agent uses the following tools:
- **Web Search**: DuckDuckGo search for general information
- **PDF Fetcher**: Downloads and extracts text from PDF documents
- **Financial Parser**: Extracts structured financial metrics
- **News API**: Searches for recent news articles
- **Web Scraper**: Extracts content from web pages
- **Social Search**: Finds discussions on Reddit, Twitter/X
- **Review Scraper**: Searches employee and customer reviews
- **Market Search**: Finds competitive and industry information

## Requirements

- Python 3.11+
- Google API Key (for Gemini)
- Internet connection (for web searches and data fetching)

## Limitations

This is a POC implementation. Key limitations:
- Uses publicly available data only
- Financial precision is approximate (focus on trends, not exact numbers)
- Rate limits may apply to web searches
- Some sources may require manual verification
- Not production-ready (no error recovery, rate limiting, etc.)

## Future Enhancements

Potential improvements:
- Add more data sources (SEC EDGAR, Bloomberg, etc.)
- Implement caching to reduce API calls
- Add parallel processing for faster research
- Improve PDF parsing accuracy
- Add support for multiple companies (comparative analysis)
- Export to PDF format
- Add interactive web interface

## License

[Add your license here]

## Contributing

[Add contribution guidelines if applicable]

