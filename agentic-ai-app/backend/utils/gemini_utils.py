import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise Exception("GEMINI_API_KEY not set in environment variables")

genai.configure(api_key=api_key)

def analyze_resume_with_gemini(resume_text, job_description):
    model = genai.GenerativeModel("gemini-1.5-flash")

    prompt = f"""
    Act as an AI hiring assistant.
    You are provided a resume and a job description.

    Resume:
    {resume_text}

    Job Description:
    {job_description}

    Analyze and provide a match summary, strengths, and areas of improvement.
    """

    try:
        response = model.generate_content(prompt)
        # Check what attributes the response has:
        print("Gemini response:", response)
        return response.text  # or response.get('text') depending on SDK
    except Exception as e:
        print("Error calling Gemini API:", e)
        return f"Error calling Gemini API: {e}"
