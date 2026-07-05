---
title: Deep_Research
app_file: app.py
sdk: gradio
sdk_version: 6.19.0
---
# Deep Research

A Gradio app that runs an AI-powered research workflow using OpenAI agents.

## Deploying on Hugging Face Spaces

1. Create a new Hugging Face Space using the Python SDK template.
2. Upload this repository contents.
3. Set the following secrets in the Space settings:
   - `OPENAI_API_KEY`
   - `EMAIL_ADDRESS` (optional)
   - `EMAIL_PASSWORD` (optional)
   - `EMAIL_SMTP_SERVER` (optional)
   - `PUSHOVER_USER` (optional)
   - `PUSHOVER_TOKEN` (optional)
4. The app will start via the Space entrypoint.

## Notes

- The app uses Gradio and expects to be launched from the file [app.py](app.py).
- If email secrets are not provided, the workflow will skip the email step gracefully.
