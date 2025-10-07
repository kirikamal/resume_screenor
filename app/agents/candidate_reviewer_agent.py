from openai import OpenAI
from dotenv import load_dotenv
import os
from app.prompts import CANDIDATE_EVALUATION
import json

load_dotenv()

OPEN_API_KEY = os.getenv("OPEN_API_KEY")

client = OpenAI(api_key=OPEN_API_KEY)

def review_candidate(candidate_details: str, jd: str) -> str:
    prompt = CANDIDATE_EVALUATION.format(resume_json=candidate_details, jd_json=jd)

    try:
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
        )
        print("Response from OpenAI API for candidate review: ", response.choices[0].message.content)
        return response.choices[0].message.content
    except Exception as e:
        return { "error": str(e) }