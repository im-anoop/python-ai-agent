
import os
import gradio as gr

from agent.gemini_agent import GeminiAgent

# Initialize our Gemini AI Agent
agent = GeminiAgent()

# This function receives the user's message and returns Gemini's response
def chat(message, history):
    response = agent.get_response(message)
    return response

# Create the Gradio chat interface
demo = gr.ChatInterface(
    fn=chat,
    title="Python AI Agent",
    description="An AI assistant powered by Google Gemini.",
    examples=[
        "What is artificial intelligence?",
        "Explain RAG in simple terms.",
        "What is an MCP server?"
    ]
)

# Render requires the app to listen on 0.0.0.0
# PORT is provided automatically by Render
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))

    demo.launch(
        server_name="0.0.0.0",
        server_port=port
    )
