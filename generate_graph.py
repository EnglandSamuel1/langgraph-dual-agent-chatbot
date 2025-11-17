"""
Script to generate a Mermaid diagram visualization of the LangGraph agent structure.
This script creates a graph.mmd file that can be viewed in Markdown or Mermaid-compatible viewers.
"""

from langgraph.graph import StateGraph, START, END
from typing import Annotated
from langgraph.graph.message import add_messages
from typing_extensions import TypedDict

# Define State to match main.py
class State(TypedDict):
    messages: Annotated[list, add_messages]
    message_type: str | None

# Create a minimal graph structure for visualization
graph_builder = StateGraph(State)

# Add nodes (using placeholder functions)
def classifier(state): pass
def router(state): pass
def therapist(state): pass
def logical(state): pass

graph_builder.add_node("classifier", classifier)
graph_builder.add_node("router", router)
graph_builder.add_node("therapist", therapist)
graph_builder.add_node("logical", logical)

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

graph = graph_builder.compile()

# Generate Mermaid diagram
mermaid_diagram = """---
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
"""

# Write to file
with open("graph.mmd", "w") as f:
    f.write(mermaid_diagram)

print("Graph visualization generated successfully: graph.mmd")

