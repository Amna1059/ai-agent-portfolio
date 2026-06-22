from typing import Annotated
from typing_extensions import TypedDict
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_tavily import TavilySearch

from langgraph.prebuilt import ToolNode, tools_condition
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode
from dotenv import load_dotenv
import os

load_dotenv()


llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",  # Updated from gemini-1.5-flash
    temperature=0.9,
    google_api_key=os.getenv("GEMINI_API_KEY")
)

class AgentState(TypedDict):
    messages: Annotated[list, add_messages]

search_tool = TavilySearch(max_results=3)


@tool
def calculator(expression: str) -> str:
    """
    Use this to perform mathematical calculations.
    Input must be a valid math expression like '374 * 2' or '100 / 4'.
    Always use this for any math — never calculate in your head.
    """
    try:
        result = eval(expression)
        return f"{expression} = {result}"
    except Exception as e:
        return f"Error: {str(e)}"


tools= [calculator, search_tool] 

llm_with_tools=llm.bind_tools(tools)

graph= StateGraph(AgentState)
def agent_node(state: AgentState):
    response = llm_with_tools.invoke(state["messages"])
    return {"messages": [response]}

tool_node = ToolNode(tools)

graph.add_node("agent",agent_node)
graph.add_node("tools", tool_node)

graph.add_edge(START, "agent")
graph.add_conditional_edges("agent", tools_condition)
graph.add_edge("tools", "agent")

agent = graph.compile()

# RUN
response = agent.invoke({
    "messages": [HumanMessage(content="What is the GDP of Pakistan in 2025 multiplied by 2?")]
})

print(response["messages"][-1].content)