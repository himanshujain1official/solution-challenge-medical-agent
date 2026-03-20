from ocr_engine import extract_text_from_pdf
from agent_brain import simplify_medical_jargon

# TODO: Ensure you have a real medical report PDF in your folder!
PDF_FILE_PATH = "Sample blood test.pdf" 

def run_pipeline():
    try:
        # Step 1: Get the raw text from the local PDF
        print(f"\n[1/2] Extracting text from {PDF_FILE_PATH}...")
        raw_text = extract_text_from_pdf(PDF_FILE_PATH)
        
        # Step 2: Pass that text to Gemini
        print("\n[2/2] Sending extracted text to the Medical Agent...")
        final_data = simplify_medical_jargon(raw_text)
        
        # Step 3: Print the final result
        print("\n=== FINAL AI OUTPUT ===")
        print(final_data)

    except Exception as e:
        print(f"\nPipeline failed: {e}")

if __name__ == "__main__":
    run_pipeline()