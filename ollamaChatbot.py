
import os
import asyncio

from agent_framework import Agent, tool
from agent_framework_ollama import OllamaChatClient
from typing import Annotated
from pydantic import Field


print("System Start")

async def main():
  
    talk = input("What would you like to ask the agent? -- ")

    #Initiates LLM
    client = OllamaChatClient(model_id="llama3.2:latest")

    #Sets up Agent
    agent = Agent(
        client=client,
        name="Assistant",
        instructions="You are a helpful assistant. Keep your answers brief",   
    )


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

