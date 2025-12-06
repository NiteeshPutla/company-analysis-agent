from src.graph.workflow import create_research_graph
from src.graph.state import ResearchState
import os
from datetime import datetime


def main():
    """Main entry point for the company analysis agent."""
    # Get company name from user or environment
    company_name = os.getenv("COMPANY_NAME", input("Enter company name: ").strip())
    
    if not company_name:
        print("Error: Company name is required.")
        return
    
    # Initialize state
    initial_state: ResearchState = {
        "company_name": company_name,
        "geographic_focus": os.getenv("GEOGRAPHIC_FOCUS", "global"),
        "industry_focus": os.getenv("INDUSTRY_FOCUS", "any"),
        "time_horizon": os.getenv("TIME_HORIZON", "last 1 year"),
        "company_profile": {},
        "company_verified": False,
        "financial_data": {},
        "news_events": [],
        "sentiment_data": {},
        "competitive_data": {},
        "synthesis": {},
        "insights": {},
        "sources_used": [],
        "research_depth": "standard",
        "warnings": [],
        "final_report": ""
    }
    
    # Check for API key
    if not os.getenv("GOOGLE_API_KEY"):
        print("Warning: GOOGLE_API_KEY not set. Please set it in your environment.")
        print("You can set it with: export GOOGLE_API_KEY='your-key-here'")
        return
    
    print(f"\n{'='*60}")
    print(f"Starting Research Agent for: {company_name}")
    print(f"{'='*60}\n")
    
    # Create and run the graph
    graph = create_research_graph()
    
    try:
        # Run the workflow
        final_state = graph.invoke(initial_state)
        
        # Display results
        print(f"\n{'='*60}")
        print("RESEARCH COMPLETE")
        print(f"{'='*60}\n")
        
        # Print warnings if any
        if final_state.get("warnings"):
            print("Warnings:")
            for warning in final_state["warnings"]:
                print(f"  - {warning}")
            print()
        
        # Save report to file
        report = final_state.get("final_report", "")
        if report:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"research_report_{company_name.replace(' ', '_')}_{timestamp}.md"
            
            with open(filename, "w", encoding="utf-8") as f:
                f.write(f"# Company Research Report: {company_name}\n\n")
                f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
                f.write("---\n\n")
                f.write(report)
            
            print(f"Report saved to: {filename}\n")
            print("="*60)
            print("REPORT PREVIEW")
            print("="*60)
            print(report[:2000])  # Print first 2000 characters
            if len(report) > 2000:
                print("\n... (truncated, see full report in file)")
        else:
            print("Error: No report generated.")
            
    except Exception as e:
        print(f"Error running research agent: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()