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
    # Header Banner
    gr.HTML(
        """
        <div class="header-container">
            <h1 class="gradient-text">🔍 Deep Research Agent</h1>
            <p class="subtitle">An advanced AI multi-agent workflow that plans searches, extracts facts, and writes executive-ready reports.</p>
        </div>
        """
    )

    with gr.Row():
        # Left Panel (Inputs and Summaries)
        with gr.Column(scale=4):
            with gr.Group():
                query = gr.Textbox(
                    label="Research Topic / Prompt",
                    placeholder="Enter what you want to research (e.g. Most popular AI Agent Frameworks in 2026)",
                    lines=3,
                )
                btn = gr.Button("🔍 Generate Deep Report", variant="primary")

            with gr.Group():
                summary = gr.Textbox(
                    label="💡 Executive Summary",
                    placeholder="The summary will appear here once the report generation begins...",
                    lines=6,
                )

            with gr.Group():
                followups = gr.Textbox(
                    label="📌 Recommended Follow-up Topics",
                    placeholder="Recommended areas for further research will be listed here...",
                    lines=5,
                )

        # Right Panel (The Report itself)
        with gr.Column(scale=6):
            with gr.Group():
                gr.HTML("<div class='report-header'>📋 Detailed Research Report</div>")
                report = gr.Markdown(
                    value="*Enter a research topic on the left and click 'Generate Deep Report' to start...*"
                )

    btn.click(
        generate,
        inputs=query,
        outputs=[summary, report, followups],
    )


if __name__ == "__main__":
    demo.launch(
        server_name=os.environ.get("GRADIO_SERVER_NAME", "0.0.0.0" if os.environ.get("SYSTEM") == "spaces" else "127.0.0.1"),
        server_port=int(os.environ.get("PORT", 7860)),
        share=False,
        css=css,
        theme=gr.themes.Default(primary_hue="blue", secondary_hue="slate"),
    )
