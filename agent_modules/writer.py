from config import Agent, MODEL_NAME, trace, Runner
from .search import tasks
from models.schema import ReportData

async def writer_agent_workflow(input_message=tasks):
    INSTRUCTIONS = """
    You are a senior researcher tasked with writing a cohesive report for a research query.
    You will be provided with the original query, and some research.
    Generate a comprehensive report based on the research and the query.
    The final output should be in markdown format, and it should be lengthy and detailed. Aim 
    for 5-10 pages of content, at least 1000 words.
    """

    writer_agent = Agent[any](name="Writer Agent", instructions=INSTRUCTIONS, model=MODEL_NAME, output_type=ReportData)

    with trace("Writer Agent: "):
        result = await Runner.run(writer_agent, input_message)
    
    return result.final_output