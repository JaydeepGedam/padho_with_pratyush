
from conversation_manager import (
    get_conversation_history,
    create_conversation,
    add_message
)

from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from schemas import ChatRequest
from llm_client import get_llm_response

app = FastAPI(
    title="Streaming Chatbot",
    description="An AI-powered assistant which streams responses."
)


@app.post("/chat/stream")
async def chat_stream(request: ChatRequest):

    # Step 1: Get or create conversation
    if request.conversation_id is None:
        conversation_id = create_conversation(request.user_id)
    else:
        conversation_id = request.conversation_id

        try:
            get_conversation_history(
                request.user_id,
                conversation_id
            )
        except ValueError:
            raise HTTPException(
                status_code=404,
                detail="Conversation not found."
            )

    # Step 2: Add user message
    add_message(
        request.user_id,
        conversation_id,
        "user",
        request.message
    )

    # Step 3: Retrieve updated history
    history = get_conversation_history(
        request.user_id,
        conversation_id
    )

    # Step 4: Stream LLM response
    async def generate():
        assistant_response = ""

        try:
            async for chunk in get_llm_response(history):
                assistant_response += chunk
                yield chunk

            # Step 5: Save complete assistant response
            add_message(
                request.user_id,
                conversation_id,
                "assistant",
                assistant_response
            )

        except Exception as error:
            print("Streaming error:", str(error))
            yield "\n[ERROR] Unable to complete response."

    # Step 6: Return streaming response
    return StreamingResponse(
        generate(),
        media_type="text/plain",
        headers={
            "X-Conversation-ID": conversation_id,
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no"
        }
    )