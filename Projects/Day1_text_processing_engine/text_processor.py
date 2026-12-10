from llm_client import chat

def summarize_text(text: str) -> str:
    system_prompt = "you are an intelligent system which is expert in understanding the input text and summarizing it into simple language to give output."
    return chat(system_prompt, text)

def analyze_sentiment(text: str) -> str:
    system_prompt = "you are an intelligent system which is expert in understanding the sentiment of the input text and classifying it into positive, negative or neutral sentiment. give the output in one word."
    return chat(system_prompt, text)

user_prompt_summarization = """Artificial intelligence is changing the way businesses operate.
Companies are using AI to automate repetitive tasks, improve
customer service, and analyze large amounts of data.
This helps organizations save time and make better decisions."""

# print("Summarization: ", summarize_text(user_prompt_summarization))

user_prompt_sentiment = '''The phone is reasonably good, but the battery performance
is disappointing. The camera is excellent, although the
price is higher than expected.'''

print("Sentiment: ", analyze_sentiment(user_prompt_sentiment))