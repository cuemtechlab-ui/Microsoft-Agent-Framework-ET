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
    return f"The weather in {location} is {conditions[randint(0, 3)]} with a high of {randint(0, 5)}°C."

async def main():
  
    # talk = input("What would you like to ask the agent? -- ")

    #Initiates LLM
    client = OllamaChatClient(model_id="llama3.1:8b")

    #Sets up Agent
    Weather = Agent(
        client=client,
        name="Assistant",
        instructions="You are a weather assistant. Use the get_weather tool to give information for an answer",   
       tools = [get_weather],
    )

     #Sets up Agent
    reviewer = Agent(
        client=client,
        name="reviewer",
        instructions="You are a fact-checker for a weather report tool. Give brief feedback on the accuracy of the previous assistant message. If there is a report, provide a 1-sentence validation of its accuracy." +
                     "If you see no report, say 'No report found to review.'",
    )

    #------------------------------------------------------ Connector --------------------------------------------
    from agent_framework.orchestrations import SequentialBuilder

    # 2) Build sequential workflow: writer -> reviewer
    workflow = SequentialBuilder(participants=[Weather, reviewer]).build()

    # #initiates question and response
    # response = await Weather.run(talk)
    # print(f"Agent: {response}")

    #------------------------------------------------------ Final Output --------------------------------------------
    from typing import Any, cast
    from agent_framework import Message, WorkflowEvent

    # 3) Run and print final conversation
    outputs: list[list[Message]] = []
    async for event in workflow.run("What is the weather in the Sahara Desert?", stream=True):
        if event.type == "output":
            outputs.append(cast(list[Message], event.data))

# ... inside main() after the workflow.run loop ...

    if outputs:
        print("\n===== Final Conversation =====")
        # We take the messages from the final event
        final_history = outputs[-1] 
        
        display_count = 1
        for msg in final_history:
            # Only print if there is actual text to show
            if msg.text and msg.text.strip():
                name = msg.author_name or msg.role
                print(f"{'-' * 60}")
                print(f"{display_count:02d} [{name}]")
                print(f"{msg.text}")
                display_count += 1



if __name__ == "__main__":
     asyncio.run(main())

