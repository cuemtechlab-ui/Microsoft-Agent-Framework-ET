# pip install agent-framework --pre
# Use `az login` to authenticate with Azure CLI
import os
import asyncio

from agent_framework import Agent, tool
from agent_framework_ollama import OllamaChatClient
from random import randint
from typing import Annotated
from pydantic import Field


print("System Start")

@tool(approval_mode= "never_require")
def get_weather(
    location: Annotated[str, Field(description="The location to get the weather for.")],
) -> str:
    """Get the weather for a given location."""
    conditions = ["sunny", "cloudy", "rainy", "stormy"]
    return f"The weather in {location} is {conditions[randint(0, 3)]} with a high of {randint(0, 70)}°C."

async def main():
  
    talk = input("What would you like to ask the agent? -- ")

    #Initiates LLM
    client = OllamaChatClient(model_id="llama3.2:latest")

    #Sets up Agent
    agent = Agent(
        client=client,
        name="Assistant",
        instructions="You are a helpful weather assistant. Use the get_weather tool to make your answer",   
       tools = [get_weather],
    )



      # <multi_turn>
    # Create a session to maintain conversation history
    session = agent.create_session()

    #initiates question and response
    response = await agent.run(talk,session = session)
    print(f"Agent: {response}")


    talk = input("What else would you like to ask the agent? -- ")
    #initiates question and response
    response = await agent.run(talk,session = session)
    print(f"Agent: {response}")
    

if __name__ == "__main__":
     asyncio.run(main())

