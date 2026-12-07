# Microsoft Agent Framework: Basic Agents

This folder contains two beginner-friendly examples using Microsoft Agent Framework and an OpenAI chat model:

- `hr_agent.py` generates and streams a short HR response.
- `weather_news.py` defines a `get_weather` tool and lets the agent use it to answer a weather question.

## Prerequisites

- Python installed
- An OpenAI API key

## Setup

From this folder, create and activate a virtual environment, then install the dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install agent-framework-openai python-dotenv ddgs
```

On Windows PowerShell, activate the environment with:

```powershell
.venv\Scripts\Activate.ps1
```

Create a `.env` file in this folder:

```dotenv
OPENAI_API_KEY=your_api_key_here
```

Run either example:

```bash
python hr_agent.py
python weather_news.py
```

The HR example streams response updates to the terminal. The weather example asks for a city and gives the agent access to the `get_weather` tool.

## Using `Annotated` for tool parameters

In `weather_news.py`, the `city` parameter is declared like this:

```python
from typing import Annotated
from pydantic import Field

def get_weather(city: Annotated[str, Field(description="City name")]) -> str:
    ...
```

`str` is the actual type. `Field(description="City name")` is metadata that the Agent Framework uses when it builds the tool's parameter schema. This helps the model understand what value to provide.

`Annotated` is useful when a library or framework reads the extra metadata. It is not required for a normal string parameter, and the metadata itself does not validate values or make the parameter optional.

### Other examples

Add a description or constraints to a Pydantic field:

```python
from typing import Annotated
from pydantic import Field

Temperature = Annotated[float, Field(ge=-90, le=60, description="Temperature in Celsius")]
```

Use plain annotations when there is no metadata for a library to consume:

```python
def get_weather(city: str) -> str:
    ...
```

## Async and streaming in `hr_agent.py`

`agent.run(...)` is asynchronous, so the example awaits it inside `async def main()`. `asyncio.run(main())` starts the async entry point. With `stream=True`, `async for` receives response updates as they arrive.

## Security

Keep your API key in `.env`; do not hard-code it or commit it. The folder's `.gitignore` excludes `.env` files and local Python artifacts.
