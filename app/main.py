from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.agent import TermsAnalyzer
from app.utils import extract_text_from_pdf, preprocess_text
from pydantic import BaseModel
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI(title="Terms & Conditions Summarizer API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY not found in environment")

analyzer = TermsAnalyzer(GOOGLE_API_KEY)

class TextInput(BaseModel):
    text: str

@app.get("/")
async def health_check():
    return {"status": "healthy", "service": "Terms Analyzer API"}

@app.post("/summarize/upload")
async def summarize_upload(file: UploadFile = File(...)):
    """Upload PDF or TXT file for summarization."""
    try:
        content = await file.read()
        
        if file.filename.endswith('.pdf'):
            text = extract_text_from_pdf(content)
        elif file.filename.endswith('.txt'):
            text = content.decode('utf-8')
        else:
            raise HTTPException(status_code=400, detail="Only PDF and TXT files supported")
        
        text = preprocess_text(text)
        
        if len(text) < 100:
            raise HTTPException(status_code=400, detail="Document too short")
        
        result = analyzer.analyze_document(text)
        
        return JSONResponse({
            "success": True,
            "summary": result,
            "document_length": len(text)
        })
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Processing error: {str(e)}")

@app.post("/summarize/text")
async def summarize_text(input_data: TextInput):
    """Submit raw text for summarization."""
    try:
        text = preprocess_text(input_data.text)
        
        if len(text) < 100:
            raise HTTPException(status_code=400, detail="Text too short")
        
        result = analyzer.analyze_document(text)
        
        return JSONResponse({
            "success": True,
            "summary": result,
            "document_length": len(text)
        })
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Processing error: {str(e)}")
