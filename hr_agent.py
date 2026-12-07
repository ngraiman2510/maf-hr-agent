import asyncio

import dotenv
from agent_framework import Agent
from agent_framework.openai import OpenAIChatClient

dotenv.load_dotenv()


async def main():
    agent = Agent(
        client=OpenAIChatClient(model="gpt-4o-mini"),
        instructions="You are a helpful HR assistant.",
    )
    stream = await agent.run(
        "I need to write a 5-line job description for a Junior Python Developer.",
        stream=True,
    )

    print("HR Streaming response...")
    async for update in stream:
        if update.text:
            print(update.text, end="", flush=True)


asyncio.run(main())
