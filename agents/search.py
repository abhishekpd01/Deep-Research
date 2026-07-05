from config import Agent, ModelSettings, WebSearchTool, trace, Runner, MODEL_NAME

tasks = "Most popular AI Agent Frameworks in 2026"

async def search_agent_workflow(input_message: str = tasks):
    INSTRUCTIONS="""
    You are a research assistant. Given a search term, you search the web for that term and 
    produce a concise summary of the results. The summary must be 2-3 paragraphs and less than 300 words.
    Capture the main points and be succinct. Reply only with the summary.
    """


    settings = ModelSettings(tool_choice="required")
    tools = [WebSearchTool()]

    search_agent = Agent[any](name="Search Agent", instructions=INSTRUCTIONS, tools=tools, model=MODEL_NAME, model_settings=settings)

    with trace("Search Agent: "):
        result = await Runner.run(search_agent, input_message)
    # display(Markdown(result.final_output))

    return result.final_output