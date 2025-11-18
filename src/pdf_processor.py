"""
PDF Processing Module
Extracts text from PDF files using PyMuPDF (fitz)
"""

import fitz  # PyMuPDF
import re


def extract_text_from_pdf(pdf_path: str) -> str:
    """
    Extract clean text from PDF file
    
    Args:
        pdf_path (str): Path to PDF file
        
    Returns:
        str: Extracted and cleaned text
    """
    try:
        # Open PDF document
        doc = fitz.open(pdf_path)
        text = ""
        
        # Extract text from each page
        for page_num in range(len(doc)):
            page = doc.load_page(page_num)
            page_text = page.get_text()
            text += page_text + "\n"
        
        doc.close()
        
        # Clean the text
        text = clean_text(text)
        
        return text
    
    except Exception as e:
        raise Exception(f"Error extracting text from PDF: {str(e)}")


def clean_text(text: str) -> str:
    """
    Clean extracted text by removing extra whitespace and formatting
    
    Args:
        text (str): Raw extracted text
        
    Returns:
        str: Cleaned text
    """
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)
    
    # Remove special characters but keep punctuation
    text = re.sub(r'[^\w\s.,!?;:()\-\'""]', ' ', text)
    
    # Remove multiple spaces
    text = re.sub(r' +', ' ', text)
    
    # Strip leading/trailing whitespace
    text = text.strip()
    
    return text