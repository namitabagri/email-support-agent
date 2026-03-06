from typing import TypedDict, Literal

#Define structure for email classification
class EmailClassification(TypedDict):

    '''This class defines a typed dictionary schema specifying four keys, where intent and urgency are restricted to predefined values while topic and summary can be any strings.'''

    intent: Literal["question","bug","billing","feature","complex"]
    urgency: Literal["low","medium","high","critical"]
    topic: str
    summary: str

class EmailAgentState(TypedDict):

    '''This class is again a TypedDict, meaning it defines the structure of a dictionary that represents the state of an email-handling agent.

    The dictionary represents all the information the email agent is working with at any moment. Think of it as the memory/state of the agent while processing an email.

    It stores things like:

       * the raw email
       * classification results
       * search results
       * customer history
       * draft response

       EmailAgentState
            │
            ├── email_content
            ├── sender_email
            ├── email_id
            │
            ├── classification ──► EmailClassification
            │                       ├── intent
            │                       ├── urgency
            │                       ├── topic
            │                       └── summary
            │
            ├── search_results
            ├── customer_history
            ├── draft_response
            └── messages
            So the classification object lives inside the agent state.
    
    This class defines a typed dictionary schema for the state of an email agent, encompassing raw email data, classification results, search API results, and generated content. It includes fields for the email's content, sender's email, email ID, classification details (intent, urgency, topic, summary), search results, customer history, draft response, and messages. The classification field can be None if not yet classified, and search results and customer history can also be None if not available.'''

    #Raw email data
    email_content: str
    sender_email: str
    email_id: str

    #Classification result
    classification: EmailClassification|None

    #Raw search API results
    search_results: list[str]|None
    customer_history: dict|None

    #Generated content
    draft_response: str|None
    messages: list[str]|None