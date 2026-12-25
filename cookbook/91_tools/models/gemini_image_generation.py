"""Example: Using the GeminiTools Toolkit for Image Generation

An Agent using the Gemini image generation tool.

Example prompts to try:
- "Generate an image of a dog and tell me the color of the dog"
- "Create an image of a cat driving a car"

Run `uv pip install google-genai agni` to install the necessary dependencies.
"""

import base64

from agni.agent import Agent
from agni.models.openai import OpenAIChat
from agni.tools.models.gemini import GeminiTools
from agni.utils.media import save_base64_data

# ---------------------------------------------------------------------------
# Create Agent
# ---------------------------------------------------------------------------


agent = Agent(
    model=OpenAIChat(id="gpt-5.6-luna"),
    tools=[GeminiTools()],
)

# ---------------------------------------------------------------------------
# Run Agent
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    response = agent.run(
        "Generate an image of a dog and tell me the color of the dog",
    )

    if response and response.images:
        for image in response.images:
            if image.content:
                image_base64 = base64.b64encode(image.content).decode("utf-8")
                save_base64_data(
                    base64_data=image_base64,
                    output_path=f"tmp/dog_{image.id}.png",
                )
                print(f"Image saved to tmp/dog_{image.id}.png")
