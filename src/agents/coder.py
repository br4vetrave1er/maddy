from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import create_react_agent
from src.skills.git import GitSkills
from src.skills.editor import EditorSkills
from langchain_core.tools import tool

git = GitSkills()
editor = EditorSkills()

@tool
def clone_repo(repo_name: str):
    """Clones a GitHub repository."""
    return git.sync_repo(repo_name)

@tool
def create_pr(repo_path: str, title: str, body: str, head_branch: str):
    """Creates a Pull Request."""
    return git.create_pr(repo_path, title, body, head_branch)

@tool
def read_file(path: str):
    """Reads a file."""
    return editor.read_file(path)

@tool
def write_file(path: str, content: str):
    """Writes to a file."""
    return editor.write_file(path, content)

tools = [clone_repo, create_pr, read_file, write_file]
llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash", temperature=0)

from src.prompts.coder import CODER_PROMPT

async def coder_node(state):
    agent = create_react_agent(llm, tools=tools, prompt=CODER_PROMPT)
    result = await agent.ainvoke(state)
    # Return the last message from the agent
    return {"messages": [result["messages"][-1]]}
