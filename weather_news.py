import asyncio
from typing import Annotated

import dotenv
from agent_framework import Agent, tool
from agent_framework.openai import OpenAIChatClient
from ddgs import DDGS
from pydantic import Field

dotenv.load_dotenv()


@tool
def get_weather(city: Annotated[str, Field(description="City name")]) -> str:
    """Get the current weather for a given city."""
    query = f"weather today in {city}"

    print(f"   >>> get_weather({city!r}) to DuckDuckGo API")
    return str(DDGS().news(query=query, max_results=5))


async def main():
    agent = Agent(
        client=OpenAIChatClient(model="gpt-4o-mini"),
        instructions="You are a weather news assistant. Write the short weather report about the city in 3 lines.",
        tools=[get_weather],
    )

    city = input("Enter a city name to get the current weather: ")
    response = await agent.run(f"What's the current weather in {city}?")
    print("\n------ AGENT RESPONSE ------")
    print(response.text)


asyncio.run(main())
