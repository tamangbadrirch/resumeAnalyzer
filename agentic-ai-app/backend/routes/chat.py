# from fastapi import APIRouter, UploadFile, File, Form
# from utils.gemini_utils import analyze_resume_with_gemini

# router = APIRouter()

# @router.post("/analyze")
# async def analyze(resume: UploadFile = File(...), job_description: str = Form(...)):
#     content = await resume.read()
#     resume_text = content.decode("utf-8", errors="ignore")

#     print("Received resume text:", resume_text[:200])  # first 200 chars
#     print("Received job description:", job_description[:200])

#     result = analyze_resume_with_gemini(resume_text, job_description)

#     print("Analysis result:", result[:200])

#     return {"result": result}

from fastapi import APIRouter, UploadFile, File, Form
import shutil
import os
from utils.pdf_utils import extract_text_from_pdf
from utils.gemini_utils import analyze_resume_with_gemini
import tempfile

router = APIRouter()

@router.post("/analyze")
async def analyze(resume: UploadFile = File(...), job_description: str = Form(...)):
    # Save uploaded file to a temp file
    suffix = os.path.splitext(resume.filename)[1]
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        shutil.copyfileobj(resume.file, tmp)
        temp_file_path = tmp.name
    
    # Extract text from PDF using your utility
    extracted_text = extract_text_from_pdf(temp_file_path)

    # Delete temp file
    os.remove(temp_file_path)

    print("Extracted resume text:", extracted_text[:500])  # Check first 500 chars

    # Call Gemini analysis function with extracted text and job description
    result = analyze_resume_with_gemini(extracted_text, job_description)

    print("Analysis result:", result[:500])

    return {"result": result}
