from fastapi import FastAPI, UploadFile
from fastapi.responses import JSONResponse
from app.parsepdf import parse_pdf
from app.agents.candidate_reviewer_agent import review_candidate
from app.agents.jd_extractor_agent import extract_job_description
from app.agents.resume_extractor_agent import extract_resume_data
import json

app = FastAPI()

@app.post("/screening/")
async def upload_resume(resume: UploadFile):
    print("Received resume file:", resume.filename)

    resume_text = parse_pdf(resume.file)

    candidate_details = extract_resume_data(resume_text)

    jd_text = ""
    with open ("resources/job_description.pdf", "rb") as file:
        jd_text = parse_pdf(file)

    jd_details = extract_job_description(jd_text)

    evaluation = review_candidate(candidate_details, jd_details)

    print("Evaluation result:", evaluation)

    # result_json = json.loads(evaluation)

    return JSONResponse(content=evaluation)
