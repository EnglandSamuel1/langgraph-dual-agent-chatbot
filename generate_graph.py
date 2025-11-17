"""Script to generate LangGraph visualization"""
from dotenv import load_dotenv
import os
from typing import Annotated
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langchain.chat_models import init_chat_model
from typing_extensions import TypedDict

load_dotenv()

llm = init_chat_model(model="gpt-4o-mini", api_key=os.getenv("OPENAI_API_KEY"))

class State(TypedDict):
    messages: Annotated[list, add_messages]


graph_builder = StateGraph(State)

def chatbot(state: State):
    return {"messages": [llm.invoke(state["messages"])]}

graph_builder.add_node("chatbot", chatbot)
graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", END)

graph = graph_builder.compile()

# Generate the graph visualization
try:
    # Get Mermaid representation
    mermaid_diagram = graph.get_graph().draw_mermaid()
    print("Mermaid Diagram:")
    print(mermaid_diagram)
    
    # Save to file
    with open("graph.mmd", "w") as f:
        f.write(mermaid_diagram)
    print("\nGraph visualization saved as graph.mmd")
except Exception as e:
    print(f"Could not generate Mermaid: {e}")
    print("\nGraph Structure (ASCII):")
    print(graph.get_graph())

