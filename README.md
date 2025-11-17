# Simple LangGraph Chatbot

A simple chatbot implementation using LangGraph and LangChain that processes user input through a state graph and returns AI-generated responses.

## Overview

This project demonstrates a basic LangGraph agent architecture with a single chatbot node. The agent uses OpenAI's GPT-4o-mini model to generate responses to user queries.

## Architecture

The chatbot uses a simple linear graph structure:

1. **START** → **chatbot** → **END**

The graph processes messages through a single chatbot node that invokes the OpenAI language model.

### Graph Structure

```mermaid
---
config:
  flowchart:
    curve: linear
---
graph TD;
        __start__([<p>__start__</p>]):::first
        chatbot(chatbot)
        __end__([<p>__end__</p>]):::last
        __start__ --> chatbot;
        chatbot --> __end__;
        classDef default fill:#f2f0ff,line-height:1.2
        classDef first fill-opacity:0
        classDef last fill:#bfb6fc
```

## Features

- Simple linear chatbot flow
- State management using LangGraph's state graph
- OpenAI GPT-4o-mini integration
- Environment variable configuration for API keys

## Prerequisites

- Python 3.12 or higher
- OpenAI API key

## Installation

1. Clone the repository:
```bash
git clone https://github.com/EnglandSamuel1/Simple_Langgraph_Chatbot.git
cd Simple_Langgraph_Chatbot
```

2. Create a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -e .
```

Or install manually:
```bash
pip install langchain[anthropic] langchain-openai langgraph python-dotenv ipykernel
```

4. Create a `.env` file in the root directory:
```bash
OPENAI_API_KEY=your_api_key_here
```

## Usage

Run the chatbot:
```bash
python main.py
```

Enter your message when prompted, and the chatbot will generate a response.

## Project Structure

```
Simple_Langgraph_Chatbot/
├── main.py              # Main chatbot implementation
├── generate_graph.py    # Script to generate graph visualization
├── graph.mmd            # Mermaid diagram of the graph structure
├── pyproject.toml       # Project dependencies
├── .gitignore          # Git ignore rules
├── .env                # Environment variables (not in git)
└── README.md           # This file
```

## Code Explanation

### State Definition

The state is defined as a TypedDict with messages managed by LangGraph's `add_messages` function:

```python
class State(TypedDict):
    messages: Annotated[list, add_messages]
```

### Chatbot Node

The chatbot node processes incoming messages and invokes the LLM:

```python
def chatbot(state: State):
    return {"messages": [llm.invoke(state["messages"])]}
```

### Graph Construction

The graph is built by adding the chatbot node and connecting it from START to END:

```python
graph_builder = StateGraph(State)
graph_builder.add_node("chatbot", chatbot)
graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", END)
graph = graph_builder.compile()
```

## Generating Graph Visualization

To regenerate the graph visualization:

```bash
python generate_graph.py
```

This will create a `graph.mmd` file with the Mermaid diagram representation.

## Dependencies

- `langchain[anthropic]>=1.0.7` - Core LangChain functionality
- `langchain-openai>=1.0.0` - OpenAI integration
- `langgraph>=1.0.3` - Graph-based agent orchestration
- `python-dotenv>=1.2.1` - Environment variable management
- `ipykernel>=7.1.0` - Jupyter kernel support

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

