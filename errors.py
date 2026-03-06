#transient error handling
#RetryPolicy -> Automatically retry a node when it fails.
from langgraph.types import Command, interrupt, RetryPolicy 
#Command is a special object returned by a node that tells langGraph what state updates should happen and which node to execute next.
from langgraph.graph import StateGraph
from langgraph.graph import END
from state import *

workflow = StateGraph(EmailAgentState)

#Transient Error
workflow.add_node(
    "search_documentation",
    search_documentation,
    retry_policy=RetryPolicy(max_retries=3, initial_intervention=1.0)
)

#LLM Error
def execute_tool(state: State) ->Command[Literal["agent","execute_tool"]]:
    try:
        result = run_tool(state['tool_call'])
        return Command(update={"tool_result": result}, goto="agent")
    except ToolError as e:
        #Let the LLM see what went wrong and try again
        return(Command
               update={"tool_result": f"Tool error: {str(e)}"}
               goto="agent")

#unexpected error
def send_reply(state:EmailAgentState):
    try:
        email_service.send(state["draft_response"])
    except Exception:
        raise

#User fixable errors
def lookup_customer_history(state:State)-> Command[Literal["draft_response"]]:
    if not state.get('Customer_id'):
        user_input = interrupt({ #interrupt() pauses the workflow and asks the user for input.
            "message": "Customer ID needed",
            "request" : "Please provide the customer's account ID to look up their subscription details."
        })
        return Command(
            update={"customer_id": user_input['Customer_id']},
            goto="lookup_customer_history"
        )
    
    customer_data = fetch_customer_history(state['customer_id'])
    return Command(update={"customer_history": customer_data}, goto="draft_response")   

            # '''Incoming Email
            #     │
            #     ▼
            # Classify Email
            #     │
            #     ▼
            # Search Documentation
            # (retry if transient error)
            #     │
            #     ▼
            # Agent
            #     │
            #     ▼
            # Execute Tool
            # (tool errors returned to LLM)
            #     │
            #     ▼
            # Lookup Customer History
            # (if missing → ask user)
            #     │
            #     ▼
            # Draft Response
            #     │
            #     ▼
            # Send Reply'''