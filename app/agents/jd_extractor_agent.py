from openai import OpenAI
from dotenv import load_dotenv
from app.prompts import EXTRACT_JD_DETAILS
import os
import json

load_dotenv()

OPEN_API_KEY = os.getenv("OPEN_API_KEY")

client = OpenAI(api_key=OPEN_API_KEY)

def extract_job_description(text: str) -> str:
    propmpt = EXTRACT_JD_DETAILS.format(jd_text=text)

    try:
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}]
        )

        print(f"Response from OpenAI for Job Description:", response.choices[0].message.content)
        return response.choices[0].message.content
    except Exception as e:
        return { "error": str(e) }