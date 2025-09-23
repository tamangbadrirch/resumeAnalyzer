# 🎯 Resume Analyzer AI

A full-stack AI-powered resume analyzer that helps match resumes with job descriptions using Google Gemini AI.

## 🌟 Features

- **AI-Powered Analysis**: Uses Google Gemini to analyze resume-job fit
- **PDF Support**: Extract text from PDF resumes
- **Modern UI**: Clean, responsive interface built with Next.js
- **Fast API**: High-performance backend with FastAPI
- **Real-time Processing**: Instant analysis results

## 🛠️ Tech Stack

- **Frontend**: Next.js 15, React, TypeScript, TailwindCSS
- **Backend**: FastAPI, Python
- **AI**: Google Gemini AI
- **PDF Processing**: PyPDF2

## 🚀 Local Development

### Prerequisites
- Python 3.8+
- Node.js 18+
- Git

### Backend Setup
```bash
cd backend
source venv/Scripts/activate  # Windows
pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

### Environment Variables
Create a `.env` file in the backend directory:
```
GEMINI_API_KEY=your_gemini_api_key_here
```

## 📱 Usage

1. Open http://localhost:3000
2. Upload your resume (PDF format)
3. Paste the job description
4. Click "Analyze" to get AI insights

## 🌐 Deployment

- **Backend**: Deployed on Render
- **Frontend**: Deployed on Vercel

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

MIT License - see LICENSE file for details.