from config import groq_api_key
from groq import Groq
from schemas import Resume
import json

groq_client = Groq(api_key=groq_api_key)
model="openai/gpt-oss-120b"
response_format={"type": "json_object"}

schema = json.dumps(Resume.model_json_schema(), indent=2)
# schema=Resume.model_json_schema()
# print(schema)

def extract_resume(text: str):
    system_prompt = {
        "role": "system",
        "content": f"""Your job is to extract the information from given resume text and return a valid json as per {schema}. Use null for missing individual fields, use empty arrays for missing fields. Never invent information by yourself. Extract employment dates without calculating total experience.
        Date formatting rules:
        - Return employment dates strictly in YYYY-MM format.
        - Convert dates like January 2022 into 2022-01.
        - If employment is ongoing and the resume says Present or Currently Working, return null for end_date.
        - If the date is missing or cannot be determined, return null.
        """
    }
    user_prompt = {
        "role": "user",
        "content": text
    }
    messages = [system_prompt, user_prompt]
    response = groq_client.chat.completions.create(
        model=model,
        messages=messages,
        response_format=response_format
    )
    return Resume.model_validate_json(response.choices[0].message.content)

text="""
John Doe
Email: john@gmail.com

Skills: Python, FastAPI, React, SQL

Experience:
Software Engineer at ABC Technologies
January 2022 - December 2024

Senior Software Engineer at XYZ Solutions
January 2025 - Present

Education:
B.Tech in Computer Science
XYZ University
Graduated in 2021
"""

result = extract_resume(text)
print(result)
print(result.model_dump())