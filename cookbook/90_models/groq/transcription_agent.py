"""Run `uv pip install groq` to install dependencies."""

from agni.agent import Agent
from agni.models.openai import OpenAIChat
from agni.tools.models.groq import GroqTools

# ---------------------------------------------------------------------------
# Create Agent
# ---------------------------------------------------------------------------

url = "https://agni-public.s3.amazonaws.com/demo_data/sample_conversation.wav"

agent = Agent(
    name="Groq Transcription Agent",
    model=OpenAIChat(id="gpt-5.2"),
    tools=[GroqTools(exclude_tools=["generate_speech"])],
)

agent.print_response(f"Please transcribe the audio file located at '{url}' to English")

# ---------------------------------------------------------------------------
# Run Agent
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    pass
