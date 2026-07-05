from config import HOW_MANY_SEARCHES, Agent, Runner, trace, MODEL_NAME
from .search import tasks
from models.schema import WebSearchPlan

async def planner_agent_workflow(query: str = tasks):
    INSTRUCTIONS = f"""
    You are a research assistant. Given a user query, come up with a set of web searches
    to perform to best answer the query. Output {HOW_MANY_SEARCHES} terms to query for.
    """

    planner_agent = Agent[any](name = "Planner Agent", instructions=INSTRUCTIONS, model=MODEL_NAME, output_type=WebSearchPlan)

    with trace("Planner Agent: "):
        result = await Runner.run(planner_agent, query)

    return result.final_output