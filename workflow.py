import asyncio
from models.schema import WebSearchItem, ReportData
from config import trace

from agents.planner import planner_agent_workflow
from agents.email import email_agent_workflow
from agents.search import search_agent_workflow
from agents.writer import writer_agent_workflow

async def run_searches(query: str):
    print("Planning Search......")
    searches = await planner_agent_workflow(f"Query: {query}")

    print(f"Will Perform {len(searches.searches)} searches")
    tasks = [search(item) for item in searches.searches]
    results = await asyncio.gather(*tasks)
    print("Finished searching")
    return results

async def search(item: WebSearchItem):
    input_message = f"Search term: {item.query}\nReason for searching: {item.reason}"
    result = await search_agent_workflow(input_message)
    return result

async def write_report(query: str, search_results: list[str]):
    print("Thinking about report...")
    input_message = f"Original query: {query}\nSummarized search results: {search_results}"
    result = await writer_agent_workflow(input_message)
    print("Finished writing report")
    return result

async def send_report_email(report: ReportData):
    print("Writing email...")
    result = await email_agent_workflow(report.markdown_report)
    print("Email sent")
    return result

"""FINAL CALLING"""
async def run_workflow():
    query ="Most popular AI Agent frameworks in 2026"

    with trace("Research trace"):
        print("Starting research...")
        search_results = await run_searches(query)
        report = await write_report(query, search_results)
        await send_report_email(report)  
        print("Hooray!")

# asyncio.run(run_workflow())