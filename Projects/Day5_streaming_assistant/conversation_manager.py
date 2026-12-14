import uuid

conversations = {}

def create_conversation(user_id: str) -> str:
    conversation_id = str(uuid.uuid4())

    if user_id not in conversations:
        conversations[user_id] = {}

    conversations[user_id][conversation_id] = [
        {
            "role": "system",
            "content": "You are a helpful AI assistant."
        }
    ]
    
    return conversation_id


def get_conversation_history(user_id: str, conversation_id: str) -> list:
    if user_id not in conversations:
        raise ValueError("Invalid user ID")

    if conversation_id not in conversations[user_id]:
        raise ValueError("Conversation not found for this user")

    return conversations[user_id][conversation_id]

def add_message(
    user_id: str,
    conversation_id: str,
    role: str,
    content: str
) -> None:
    if role not in ("user", "assistant"):
        raise ValueError("Invalid message role")

    if not isinstance(content, str) or not content.strip():
        raise ValueError("Message content cannot be empty")

    history = get_conversation_history(user_id, conversation_id)

    history.append({
        "role": role,
        "content": content.strip()
    })