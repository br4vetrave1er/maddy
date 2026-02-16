from typing import Literal
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel
from src.state import AgentState

from src.prompts.orchestrator import ORCHESTRATOR_PROMPT

# Define members
members = ["Coder", "Researcher"]
system_prompt = ORCHESTRATOR_PROMPT.format(members=members)


options = ["FINISH"] + members

class RouteResponse(BaseModel):
    next: Literal["FINISH", "Coder", "Researcher"]
    response: str | None = None

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system_prompt),
        MessagesPlaceholder(variable_name="messages"),
        (
            "system",
            "Given the conversation above, who should act next?"
            " Or should we FINISH? Select one of: {options}."
            " If you select FINISH, please provide a response to the user in the 'response' field."
            " If you select a worker, you can also provide a 'response' to explain your decision.",
        ),
    ]
).partial(options=str(options), members=", ".join(members))

llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash", temperature=0)

async def supervisor_node(state: AgentState):
    supervisor_chain = prompt | llm.with_structured_output(RouteResponse)
    result = await supervisor_chain.ainvoke(state)
    
    output = {"next": result.next}
    if result.response:
        from langchain_core.messages import AIMessage
        output["messages"] = [AIMessage(content=result.response, name="Supervisor")]
        
    return output
