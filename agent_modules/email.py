from config import Agent, MODEL_NAME, Runner
from tools.email_tool import send_email_tool

async def email_agent_workflow(input_message: str):
    INSTRUCTIONS="""
    You are provided with a detailed report. Use your tool to send an email, converting the report into
    a clean, well presented HTML email with an appropriate subject line.
    """

    email_agent = Agent[any](name="Email Agent", instructions=INSTRUCTIONS, model=MODEL_NAME, tools=[send_email_tool])

    result = await Runner.run(email_agent, input_message)
    return result.final_output