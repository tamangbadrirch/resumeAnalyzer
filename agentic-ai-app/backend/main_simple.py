from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
import os

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello, Resume Analyzer Backend!"}

# Enable CORS for frontend to call backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Or ["http://localhost:3000"] for stricter setup
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Simple analyze endpoint for testing
@app.post("/api/analyze")
async def analyze(resume: UploadFile = File(...), job_description: str = Form(...)):
    # For now, just return a simple response to test the connection
    resume_content = await resume.read()
    resume_text = resume_content.decode("utf-8", errors="ignore")
    
    return {
        "result": f"Analysis complete! Resume filename: {resume.filename}, Job description length: {len(job_description)} characters. Resume preview: {resume_text[:200]}..."
    }

# Commented out for testing
# from routes.chat import router as chat_router
# app.include_router(chat_router, prefix="/api")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)