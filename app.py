
import gradio as gr

from agent.gemini_agent import GeminiAgent


# Initialize our Gemini agent
agent = GeminiAgent()


# Function called whenever a user sends a message
def chat(message, history):

    # Send message to Gemini agent
    response = agent.get_response(message)

    # Return response to Gradio
    return response


# Create the chat interface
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


# Start the application
if __name__ == "__main__":
    demo.launch()
