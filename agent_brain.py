import google.generativeai as genai
import os
from dotenv import load_dotenv
import json

# Load the hidden variables from the .env file
load_dotenv()

# Securely fetch the API key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=GEMINI_API_KEY)

def simplify_medical_jargon(raw_medical_text):
    """Passes the raw OCR text to Gemini to structure and simplify."""
    # Using the updated 2.5 flash model that works with your API key
    model = genai.GenerativeModel('gemini-2.5-flash')

    prompt = f"""
    You are an expert medical literacy assistant. 
    I will provide you with raw text extracted from a medical report.
    Your job is to extract the key biological markers, their values, and explain what they mean in simple, 8th-grade level English.

    Output the result STRICTLY as a JSON object with this exact structure:
    {{
        "patient_markers": [
            {{
                "marker_name": "string",
                "value": "string",
                "status": "Normal | High | Low",
                "simple_explanation": "string"
            }}
        ],
        "general_summary": "string"
    }}

    Raw Medical Text:
    {raw_medical_text}
    """

    print("Analyzing biological data with Gemini...")
    response = model.generate_content(prompt)
    
    # Clean up the response to ensure it's pure JSON
    result = response.text.replace("```json", "").replace("```", "").strip()
    return result