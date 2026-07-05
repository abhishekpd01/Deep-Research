import asyncio
from models.schema import WebSearchItem, ReportData
from config import EMAIL_ADDRESS, EMAIL_PASSWORD, EMAIL_SMTP_SERVER, trace

from agent_modules.planner import planner_agent_workflow
from agent_modules.email import email_agent_workflow
from agent_modules.search import search_agent_workflow
from agent_modules.writer import writer_agent_workflow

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
async def run_workflow(query: str):
    with trace("Research trace"):
        print(f"Starting research for: {query}")
        search_results = await run_searches(query)
        report = await write_report(query, search_results)

        if EMAIL_ADDRESS and EMAIL_PASSWORD and EMAIL_SMTP_SERVER:
            await send_report_email(report)
        else:
            print("Skipping email step: email credentials are not configured")

        print("Research complete")
        return report

# asyncio.run(run_workflow("Most popular AI Agent frameworks in 2026"))