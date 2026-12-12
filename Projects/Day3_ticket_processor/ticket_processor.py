from prompts import CLASSIFICATION_SYSTEM_PROMPT, CLASSIFICATION_USER_PROMPT, URGENCY_SYSTEM_PROMPT, URGENCY_USER_PROMPT, CLASSIFICATION_RETRY_PROMPT
from llm_client import generate
from schemas import TicketClassification, TicketUrgency
from pydantic import ValidationError

def classify_ticket(ticket_text, max_retries: int = 2) -> TicketClassification:
    if not ticket_text or not ticket_text.strip():
        raise ValueError("Ticket cannot be empty")

    if max_retries < 0:
        raise ValueError("max_retries cannot be negative")
    
    user_prompt = CLASSIFICATION_USER_PROMPT.format(
            ticket=ticket_text
    )

    for attempt in range(max_retries+1):

        response = generate(CLASSIFICATION_SYSTEM_PROMPT, user_prompt, temperature=0, max_tokens=1000)

        # Parse JSON and validate using Pydantic
        try:
            return TicketClassification.model_validate_json(response)

        except ValidationError as error:
            retry_user_prompt = CLASSIFICATION_RETRY_PROMPT.format(ticket = ticket_text, error = error)
            if attempt == max_retries:
                raise ValueError(
                    "Unable to classify ticket after retries"
                ) from error

            user_prompt=retry_user_prompt
            
    raise RuntimeError("Unexpected classification failure")

def detect_urgency(ticket_text: str, category: str) -> TicketUrgency:
    if not ticket_text or not ticket_text.strip():
        raise ValueError("Ticket cannot be empty")
    
    user_prompt = URGENCY_USER_PROMPT.format(
        ticket = ticket_text,
        category = category
    )
    response = generate(URGENCY_SYSTEM_PROMPT, user_prompt, temperature=0, max_tokens=1000)

    try:
        return TicketUrgency.model_validate_json(response)

    except ValidationError as error:
        print("Pydantic validation failed:", error)
        raise

def process_ticket(ticket: str):
    category = classify_ticket(ticket)
    urgency = detect_urgency(
        ticket,
        category.category
    )
    return {
        "classification": category.model_dump(),
        "urgency": urgency.model_dump()
    }