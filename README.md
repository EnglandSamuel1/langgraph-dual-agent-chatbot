# LangGraph Dual-Agent Chatbot

An intelligent chatbot system built with LangGraph that automatically routes user messages to specialized agents based on message classification. The system uses AI-powered classification to determine whether a message requires emotional support (Therapist Agent) or logical/factual responses (Logical Agent).

## 🎯 Overview

This project demonstrates a sophisticated LangGraph agent architecture that intelligently routes user queries to specialized agents. The system uses structured output classification to analyze incoming messages and route them to the most appropriate agent:

- **Therapist Agent**: Provides emotional support, empathy, and therapeutic responses
- **Logical Agent**: Delivers factual information, logical analysis, and practical solutions

## 🏗️ Architecture

The chatbot uses a multi-stage graph structure with intelligent routing:

1. **START** → **Classifier** → **Router** → **Therapist/Logical Agent** → **END**

### Graph Structure

```mermaid
---
config:
  flowchart:
    curve: linear
---
graph TD;
    __start__([<p>__start__</p>]):::first
    classifier[classifier<br/>Classify Message Type]
    router{router<br/>Route Based on Type}
    therapist[therapist<br/>Therapist Agent]
    logical[logical<br/>Logical Agent]
    __end__([<p>__end__</p>]):::last
    
    __start__ --> classifier;
    classifier --> router;
    router -->|emotional| therapist;
    router -->|logical| logical;
    therapist --> __end__;
    logical --> __end__;
    
    classDef default fill:#f2f0ff,line-height:1.2
    classDef first fill-opacity:0
    classDef last fill:#bfb6fc
    classDef classifier fill:#e1f5ff
    classDef router fill:#fff4e1
    classDef therapist fill:#ffe1f5
    classDef logical fill:#e1ffe1
```

### Components

#### 1. **Classifier Node**
- Analyzes incoming user messages using structured output
- Classifies messages as either `"emotional"` or `"logical"`
- Uses GPT-4o-mini with Pydantic schema for reliable classification

#### 2. **Router Node**
- Routes messages based on classification result
- Defaults to logical agent if classification is unclear
- Implements conditional edge logic for dynamic routing

#### 3. **Therapist Agent**
- Specialized for emotional support and therapeutic responses
- Provides empathetic, supportive, and understanding responses
- Focuses on feelings, personal problems, and emotional well-being

#### 4. **Logical Agent**
- Specialized for factual information and logical analysis
- Provides clear, concise, and accurate responses
- Focuses on facts, information, and practical solutions

## ✨ Features

- **Intelligent Message Classification**: AI-powered classification using structured output
- **Dual-Agent System**: Specialized agents for different types of queries
- **Dynamic Routing**: Conditional routing based on message analysis
- **State Management**: Robust state management using LangGraph's state graph
- **OpenAI Integration**: Uses GPT-4o-mini for both classification and responses
- **Environment Variable Configuration**: Secure API key management

## 📋 Prerequisites

- Python 3.12 or higher
- OpenAI API key
- pip or uv package manager

## 🚀 Installation

1. **Clone the repository:**
```bash
git clone https://github.com/EnglandSamuel1/langgraph-dual-agent-chatbot.git
cd langgraph-dual-agent-chatbot
```

2. **Create a virtual environment:**
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. **Install dependencies:**

Using pip:
```bash
pip install -e .
```

Or install manually:
```bash
pip install langchain langchain-openai langgraph python-dotenv pydantic typing-extensions
```

Using uv (recommended):
```bash
uv sync
```

4. **Set up environment variables:**

Create a `.env` file in the root directory:
```bash
OPENAI_API_KEY=your_api_key_here
```

**⚠️ Important**: Never commit your `.env` file to version control. It's already included in `.gitignore`.

## 💻 Usage

Run the chatbot:
```bash
python main.py
```

The chatbot will prompt you for messages. Type your message and press Enter. The system will:
1. Classify your message
2. Route it to the appropriate agent
3. Return a specialized response

To exit, type `exit` when prompted.

### Example Interactions

**Emotional Query:**
```
Message: I'm feeling really stressed about work lately
Assistant: [Therapist Agent Response]
```

**Logical Query:**
```
Message: What is the capital of France?
Assistant: [Logical Agent Response]
```

## 📁 Project Structure

```
LangGraph_Agent2/
├── main.py              # Main chatbot implementation
├── generate_graph.py    # Script to generate graph visualization
├── pyproject.toml       # Project dependencies and configuration
├── .gitignore          # Git ignore rules
├── .env                # Environment variables (not in git)
└── README.md           # This file
```

## 🔧 Code Explanation

### State Definition

The state is defined as a TypedDict with messages managed by LangGraph's `add_messages` function:

```python
class State(TypedDict):
    messages: Annotated[list, add_messages]
    message_type: str | None
```

### Message Classification

The classifier uses structured output with a Pydantic model:

```python
class MessageClassifier(BaseModel):
    message_type: Literal["emotional", "logical"] = Field(
        ...,
        description="Classify if the message requires an emotional (Therapist) or logical response"
    )
```

### Graph Construction

The graph is built with nodes and conditional edges:

```python
graph_builder = StateGraph(State)
graph_builder.add_node("classifier", classify_message)
graph_builder.add_node("router", router)
graph_builder.add_node("therapist", therapist_agent)
graph_builder.add_node("logical", logical_agent)

graph_builder.add_edge(START, "classifier")
graph_builder.add_edge("classifier", "router")
graph_builder.add_conditional_edges(
    "router",
    lambda state: state.get("next"),
    {
        "therapist": "therapist",
        "logical": "logical"
    }
)
graph_builder.add_edge("therapist", END)
graph_builder.add_edge("logical", END)
```

## 📊 Generating Graph Visualization

To regenerate the graph visualization (creates `graph.mmd`):

```bash
python generate_graph.py
```

**Note**: The `graph.mmd` file is excluded from git (see `.gitignore`). The graph visualization is embedded directly in this README.

## 📦 Dependencies

- `langchain>=1.0.7` - Core LangChain functionality
- `langchain-openai>=1.0.0` - OpenAI integration
- `langgraph>=1.0.3` - Graph-based agent orchestration
- `python-dotenv>=1.2.1` - Environment variable management
- `pydantic` - Data validation and structured output
- `typing-extensions` - Extended type hints

## 🔒 Security

- API keys are stored in `.env` file (not committed to git)
- `.env` is included in `.gitignore`
- No hardcoded credentials in source code
- Uses `os.getenv()` for secure environment variable access

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Built with [LangGraph](https://github.com/langchain-ai/langgraph)
- Powered by [LangChain](https://github.com/langchain-ai/langchain)
- Uses OpenAI's GPT-4o-mini model
