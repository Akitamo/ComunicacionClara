import docx
from io import BytesIO

def extract_text_from_docx(file_stream) -> str:
    """
    Extracts full text from a DOCX file stream.
    
    Args:
        file_stream: BytesIO object or file-like object containing the DOCX file.
        
    Returns:
        str: The extracted text content.
    """
    try:
        doc = docx.Document(file_stream)
        full_text = []
        for paragraph in doc.paragraphs:
            full_text.append(paragraph.text)
        return '\n'.join(full_text)
    except Exception as e:
        raise ValueError(f"Error extracting text from DOCX: {str(e)}")
