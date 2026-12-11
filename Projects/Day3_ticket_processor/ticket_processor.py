from prompts import CLASSIFICATION_SYSTEM_PROMPT, CLASSIFICATION_USER_PROMPT, URGENCY_SYSTEM_PROMPT, URGENCY_USER_PROMPT
from llm_client import generate
from schemas import TicketClassification, TicketUrgency

def classify_ticket(ticket_text):
    user_prompt = CLASSIFICATION_USER_PROMPT.format(
            ticket=ticket_text
    )
    response = generate(CLASSIFICATION_SYSTEM_PROMPT, user_prompt)

    # Parse JSON and validate using Pydantic
    return TicketClassification.model_validate_json(response)

def detect_urgency(ticket_text: str, category: str):
    user_prompt = URGENCY_USER_PROMPT.format(
        ticket = ticket_text,
        category = category
    )
    response = generate(URGENCY_SYSTEM_PROMPT, user_prompt)

    return TicketUrgency.model_validate_json(response)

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