from fastapi import APIRouter, UploadFile, File
import shutil
import os
from ..utils.pdf_utils import extract_text_from_pdf

router = APIRouter()

@router.post("/upload_resume")
async def upload_resume(file: UploadFile = File(...)):
    # Save uploaded file temporarily
    temp_file_path = f"temp_{file.filename}"
    with open(temp_file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # Extract text from PDF
    extracted_text = extract_text_from_pdf(temp_file_path)

    # Remove the temp file
    os.remove(temp_file_path)

    # Pass extracted_text to your Gemini/OpenAI analysis function here
    analysis_result = your_analysis_function(extracted_text)  # Replace with actual call

    return {"analysis": analysis_result}
