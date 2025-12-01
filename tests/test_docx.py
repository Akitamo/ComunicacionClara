import sys
import os
from pathlib import Path
import docx
from io import BytesIO

# Add project root to path
sys.path.append(str(Path(__file__).parent.parent))

from src.extractors import docx_extractor

def test_docx_extraction():
    print("Testing DOCX extraction...")
    
    # Create a dummy DOCX
    doc = docx.Document()
    doc.add_paragraph("Hello World")
    doc.add_paragraph("This is a test document.")
    
    # Save to BytesIO
    docx_stream = BytesIO()
    doc.save(docx_stream)
    docx_stream.seek(0)
    
    # Extract
    try:
        text = docx_extractor.extract_text_from_docx(docx_stream)
        print(f"Extracted text:\n---\n{text}\n---")
        
        if "Hello World" in text and "This is a test document." in text:
            print("[OK] Extraction successful")
        else:
            print("[FAIL] Text mismatch")
            sys.exit(1)
            
    except Exception as e:
        print(f"[FAIL] Extraction error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    test_docx_extraction()
