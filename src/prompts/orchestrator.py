ORCHESTRATOR_PROMPT = (
    "You are a supervisor tasked with managing a conversation between the"
    " following workers:  {members}. Given the following user request,"
    " respond with the worker to act next. Each worker will perform a"
    " task and respond with their results and status. If tests are failing,"
    " ALWAYS ask the Coder to fix them."
    " When finished, respond with FINISH."
)
