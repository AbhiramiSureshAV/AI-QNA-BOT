"""
Text Chunking Module
Implements sliding window text chunking with overlap
"""

from typing import List, Dict
import uuid


def chunk_text(text: str, chunk_size: int = 500, overlap: int = 100) -> List[Dict[str, str]]:
    """
    Split text into overlapping chunks using sliding window approach
    
    Args:
        text (str): Input text to chunk
        chunk_size (int): Maximum size of each chunk in characters
        overlap (int): Number of characters to overlap between chunks
        
    Returns:
        List[Dict[str, str]]: List of chunks with unique IDs
    """
    if not text or chunk_size <= 0:
        return []
    
    chunks = []
    start = 0
    
    while start < len(text):
        # Calculate end position
        end = start + chunk_size
        
        # Get chunk text
        chunk_text = text[start:end]
        
        # If this isn't the last chunk and we're not at the end of text,
        # try to break at a sentence or word boundary
        if end < len(text):
            # Look for sentence boundary (. ! ?)
            last_sentence = max(
                chunk_text.rfind('.'),
                chunk_text.rfind('!'),
                chunk_text.rfind('?')
            )
            
            if last_sentence > chunk_size * 0.7:  # If sentence boundary is reasonably close
                chunk_text = chunk_text[:last_sentence + 1]
                end = start + last_sentence + 1
            else:
                # Look for word boundary
                last_space = chunk_text.rfind(' ')
                if last_space > chunk_size * 0.7:
                    chunk_text = chunk_text[:last_space]
                    end = start + last_space
        
        # Create chunk with unique ID
        chunk = {
            'id': str(uuid.uuid4()),
            'text': chunk_text.strip(),
            'start_pos': start,
            'end_pos': end
        }
        
        chunks.append(chunk)
        
        # Move start position for next chunk (with overlap)
        start = end - overlap
        
        # Prevent infinite loop
        if start >= len(text):
            break
    
    return chunks


def get_chunk_by_id(chunks: List[Dict[str, str]], chunk_id: str) -> Dict[str, str]:
    """
    Retrieve a specific chunk by its ID
    
    Args:
        chunks (List[Dict[str, str]]): List of chunks
        chunk_id (str): ID of the chunk to retrieve
        
    Returns:
        Dict[str, str]: The chunk with matching ID, or None if not found
    """
    for chunk in chunks:
        if chunk['id'] == chunk_id:
            return chunk
    return None