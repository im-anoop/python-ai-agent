
import os
from google import genai


class GeminiAgent:

    def __init__(self):

        # Read API key from environment variables.
        # Never hardcode API keys in Python files.
        api_key = os.environ.get("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY is not configured.")

        # Initialize Gemini client
        self.client = genai.Client(api_key=api_key)

        # Model used in our learning projects
        self.model = "gemini-3.5-flash-lite"

    def get_response(self, user_message):

        try:
            # Send user message to Gemini
            response = self.client.models.generate_content(
                model=self.model,
                contents=user_message
            )

            return response.text or "No response generated."

        except Exception as error:
            print(f"Gemini API Error: {error}")
            return "Sorry, something went wrong. Please try again."
