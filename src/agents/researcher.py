from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import create_react_agent
from src.skills.research import ResearchSkills
from langchain_core.tools import tool

research = ResearchSkills()

@tool
def search_web(query: str):
    """Searches the web for information."""
    return research.search(query)

tools = [search_web]
llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash", temperature=0)

from src.prompts.researcher import RESEARCHER_PROMPT

async def researcher_node(state):
    agent = create_react_agent(llm, tools=tools, prompt=RESEARCHER_PROMPT)
    result = await agent.ainvoke(state)
    return {"messages": [result["messages"][-1]]}
