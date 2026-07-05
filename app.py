import os
import gradio as gr

from workflow import run_workflow


async def generate(query):
    if not query or not query.strip():
        return "Please enter a research topic to begin.", "", ""

    report = await run_workflow(query)

    return (
        report.short_summary,
        report.markdown_report,
        "\n".join(report.follow_up_questions),
    )


with open("static/style.css", encoding="utf-8") as f:
    css = f.read()


with gr.Blocks() as demo:
    gr.Markdown("# 🔍 AI Research Agent")

    query = gr.Textbox(
        label="Research Topic",
        placeholder="Most popular AI Agent Frameworks in 2026",
    )

    btn = gr.Button("Generate Report")

    summary = gr.Textbox(label="Summary")
    report = gr.Markdown()
    followups = gr.Textbox(label="Follow-up Questions")

    btn.click(generate, inputs=query, outputs=[summary, report, followups])


if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 7860)),
        share=False,
        css=css,
    )