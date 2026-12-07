# Basic HR Assistant

A beginner-friendly example built with Microsoft Agent Framework. It sends an HR prompt to an OpenAI chat model and streams the generated response to the terminal.

## What the program does

1. Loads `OPENAI_API_KEY` from `.env`.
2. Creates an `Agent` with an HR assistant persona.
3. Runs an asynchronous prompt with streaming enabled.
4. Prints each response update as it arrives.

## Prerequisites

- Python 3.10 or newer
- An OpenAI API key

## Quick start

From the repository root:

```bash
python -m venv venv
source venv/bin/activate
pip install python-dotenv agent-framework-openai
```

Create `basic-hr-assitant/.env`:

```dotenv
OPENAI_API_KEY=your_api_key_here
```

Run the assistant:

```bash
python basic-hr-assitant/hr_agent.py
```

## Try a different prompt

Open `hr_agent.py` and change the text passed to `agent.run(...)`:

```python
stream = await agent.run(
    "Write a friendly rejection email for a software engineering role.",
    stream=True,
)
```

## How async streaming works

<details>
<summary>Why is main async?</summary>

`agent.run(...)` is an asynchronous operation because it communicates with an external API. `await` pauses this coroutine until the operation returns. `asyncio.run(main())` starts the async entry point.

</details>

<details>
<summary>What does stream=True do?</summary>

It requests the response incrementally. The `async for` loop receives and prints response chunks as they arrive instead of waiting for the entire response.

</details>

<details>
<summary>What if I do not want streaming?</summary>

You can set `stream=False`, await the result, and print it normally:

```python
response = await agent.run(
    "Write a 5-line job description for a Junior Python Developer.",
    stream=False,
)
print(response)
```

</details>

## Security

Never commit `.env` or place API keys directly in source code. The repository `.gitignore` excludes `.env` files and virtual environments.
