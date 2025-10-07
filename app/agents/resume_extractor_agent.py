from openai import OpenAI
from dotenv import load_dotenv
from app.prompts import EXTRACT_CANDIDATE_DETAILS
import os
import json

load_dotenv()

OPEN_API_KEY = os.getenv("OPEN_API_KEY")

client = OpenAI(api_key=OPEN_API_KEY)

def extract_resume_data(resume_text):
    try:
        prompt = EXTRACT_CANDIDATE_DETAILS.format(resume_text=resume_text)

        response = client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
        )

        print(f"Response from Resume extractor agent:", response.choices[0].message.content)
        return response.choices[0].message.content
    except Exception as e:
        return { "error": str(e) }

