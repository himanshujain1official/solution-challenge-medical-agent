from fastapi import FastAPI, File, UploadFile
from fastapi.responses import HTMLResponse
import shutil
import os
import json

# Import your existing engines!
from ocr_engine import extract_text_from_pdf
from agent_brain import simplify_medical_jargon

app = FastAPI()

# 1. Serve the Frontend Interface
@app.get("/", response_class=HTMLResponse)
async def serve_frontend():
    with open("index.html", "r") as f:
        return f.read()

# 2. Handle the PDF Upload and AI Processing
@app.post("/analyze")
async def analyze_report(file: UploadFile = File(...)):
    temp_file_path = f"temp_{file.filename}"
    
    # Save the uploaded file temporarily
    with open(temp_file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        # Pass the file to your OCR engine
        print(f"Extracting text from {file.filename}...")
        raw_text = extract_text_from_pdf(temp_file_path)
        
        # Pass the text to Gemini
        print("Analyzing with Gemini...")
        ai_result_string = simplify_medical_jargon(raw_text)
        
        # Convert Gemini's string into a real JSON dictionary
        result_data = json.loads(ai_result_string)
        return result_data

    except Exception as e:
        return {"error": str(e)}
    
    finally:
        # Always clean up the temporary file
        if os.path.exists(temp_file_path):
            os.remove(temp_file_path)