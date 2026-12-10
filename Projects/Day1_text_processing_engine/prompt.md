# Day 1: Smart Text Processing Engine

## Objective
Build a reusable Python application that uses an LLM API to perform four text-processing operations:
1. Summarization
2. Sentiment analysis
3. Language detection
4. Professional text rewriting

## Technology
- Python
- Groq SDK (preferred) or OpenAI SDK
- python-dotenv

## Functional Requirements

### 1. LLM Client
Create a reusable LLM client responsible for:
- Initializing the API client.
- Sending messages to the LLM.
- Accepting configurable model parameters.
- Handling API errors.
- Returning the generated response.

### 2. Text Processing
Implement four independent functions:
- summarize_text(text)
- analyze_sentiment(text)
- detect_language(text)
- rewrite_text(text)

Each function should use an appropriate system prompt and user message.

### 3. Configuration
- API key must come from environment variables.
- Model name should be configurable.
- Temperature and max_tokens should be configurable.
- Never hardcode API credentials.

### 4. Main Application
Create a CLI application that:
- Displays available operations.
- Accepts the user's operation.
- Accepts input text.
- Calls the appropriate processing function.
- Displays the result.

### 5. Error Handling
Handle:
- Empty input.
- Invalid operation.
- API authentication failure.
- Rate limit errors.
- Network/API failures.
- Unexpected empty responses.

## Code Quality
- Use reusable functions.
- Follow separation of concerns.
- Add appropriate type hints.
- Use meaningful variable names.
- Avoid unnecessary code duplication.
- Add basic logging.

## How You Should Guide Me

I am learning AI Engineering through hands-on implementation.

DO NOT generate the entire implementation immediately.

Follow this process:

1. Explain the proposed architecture.
2. Explain how the LLM API request works.
3. Explain system messages versus user messages.
4. Explain temperature and max_tokens.
5. Give me implementation tasks one at a time.
6. Let me write the code.
7. Review my code and identify mistakes.
8. Give hints before revealing solutions.
9. Suggest edge cases and testing scenarios.

At the end, ask me to explain the implementation without referring to the code.

My objective is to independently build and understand this application, not just obtain working code.