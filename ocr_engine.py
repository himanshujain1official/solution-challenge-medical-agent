import pdfplumber

def extract_text_from_pdf(file_path: str):
    """
    Reads a PDF locally using pdfplumber and extracts the text.
    """
    print(f"Reading {file_path} locally...")
    extracted_text = ""
    
    # Open the PDF and loop through every page
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                extracted_text += text + "\n"
                
    print("Local extraction complete!")
    return extracted_text