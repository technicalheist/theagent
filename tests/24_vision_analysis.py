import os
from dotenv import load_dotenv
from theagent import Agent

load_dotenv()

agent = Agent(
    name="VisionAgent",
    system_prompt="You are a highly capable AI assistant that analyzes images exactly as requested."
)

if __name__ == "__main__":
    print("Running Test 24 - Vision Analysis")
    
    # We will pass a remote image URL to test the HTTP image parser natively
    test_image_url = "https://www.python.org/static/community_logos/python-logo.png"

    print(f"Sending prompt along with image: {test_image_url}")
    
    reply = agent.run(
        user_prompt="Examine the provided image. What text and colors are in it?",
        images=[test_image_url]
    )
    
    print("\n--- Final Vision Output ---")
    print(reply)
