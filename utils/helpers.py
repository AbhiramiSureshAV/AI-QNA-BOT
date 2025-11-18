"""
Helper utilities for the AI PDF QNA Bot
"""

import os
from typing import Optional


def save_uploaded_file(uploaded_file, upload_dir: str = "data") -> str:
    """
    Save uploaded file to disk
    
    Args:
        uploaded_file: Streamlit uploaded file object
        upload_dir (str): Directory to save the file
        
    Returns:
        str: Path to saved file
    """
    try:
        # Create upload directory if it doesn't exist
        os.makedirs(upload_dir, exist_ok=True)
        
        # Generate file path
        file_path = os.path.join(upload_dir, uploaded_file.name)
        
        # Save file
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        
        return file_path
    
    except Exception as e:
        raise


def validate_pdf_file(file_path: str) -> bool:
    """
    Validate if file is a valid PDF
    
    Args:
        file_path (str): Path to file
        
    Returns:
        bool: True if valid PDF, False otherwise
    """
    try:
        import fitz  # PyMuPDF
        doc = fitz.open(file_path)
        doc.close()
        return True
    except:
        return False


