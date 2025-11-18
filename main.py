"""
AI PDF Question Answering Bot - Main Pipeline
Complete end-to-end processing pipeline
"""

import os
import sys
from dotenv import load_dotenv

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'utils'))

from src.pdf_processor import extract_text_from_pdf
from src.text_chunker import chunk_text
from src.embedding_generator import get_embedding_generator
from src.vector_store import FAISSVectorStore
from src.groq_llm import GroqLLM
from utils.helpers import validate_pdf_file

# Load environment variables
load_dotenv()


class PDFQABot:
    """
    Complete PDF Question Answering Bot Pipeline
    """
    
    def __init__(self, groq_api_key: str = None):
        """
        Initialize the PDF QA Bot
        
        Args:
            groq_api_key (str): GroqCloud API key
        """
        self.groq_api_key = groq_api_key or os.getenv("GROQ_API_KEY")
        
        if not self.groq_api_key:
            raise ValueError("GROQ_API_KEY is required. Set it in .env file or pass it directly.")
        
        # Initialize components
        self.embedding_generator = get_embedding_generator()
        self.vector_store = FAISSVectorStore()
        self.llm = GroqLLM(api_key=self.groq_api_key)
        
        # State variables
        self.pdf_processed = False
        self.chunks = []
        self.pdf_text = ""

    
    def process_pdf(self, pdf_path: str) -> dict:
        """
        Complete PDF processing pipeline
        
        Args:
            pdf_path (str): Path to PDF file
            
        Returns:
            dict: Processing results and statistics
        """
        try:
            # Validate PDF file
            if not validate_pdf_file(pdf_path):
                raise ValueError("Invalid PDF file")
            
            # Extract text from PDF
            self.pdf_text = extract_text_from_pdf(pdf_path)
            
            if not self.pdf_text.strip():
                raise ValueError("No text could be extracted from the PDF")
            
            # Chunk the text
            self.chunks = chunk_text(self.pdf_text, chunk_size=500, overlap=100)
            
            if not self.chunks:
                raise ValueError("No chunks could be created from the text")
            
            # Generate embeddings
            embeddings = self.embedding_generator.generate_embeddings(self.chunks)
            
            # Build FAISS index
            self.vector_store.build_faiss_index(embeddings, self.chunks)
            
            self.pdf_processed = True
            
            # Return processing statistics
            results = {
                'success': True,
                'text_length': len(self.pdf_text),
                'num_chunks': len(self.chunks),
                'embedding_dim': embeddings.shape[1] if len(embeddings) > 0 else 0,
                'index_size': self.vector_store.index.ntotal if self.vector_store.index else 0
            }
            
            return results
        
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    def answer_question(self, question: str, top_k: int = 5) -> dict:
        """
        Answer question using the processed PDF
        
        Args:
            question (str): User question
            top_k (int): Number of top chunks to retrieve
            
        Returns:
            dict: Answer and metadata
        """
        try:
            if not self.pdf_processed:
                raise ValueError("PDF not processed yet. Call process_pdf() first.")
            
            # Generate query embedding
            query_embedding = self.embedding_generator.generate_query_embedding(question)
            
            # Search vector store
            chunk_ids, retrieved_chunks, scores = self.vector_store.search_index(
                query_embedding, k=top_k
            )
            
            if not retrieved_chunks:
                return {
                    'success': False,
                    'error': 'No relevant chunks found'
                }
            
            # Generate answer using GroqCloud
            answer = self.llm.generate_answer_groq(question, retrieved_chunks)
            
            # Return results
            results = {
                'success': True,
                'answer': answer,
                'retrieved_chunks': retrieved_chunks,
                'chunk_ids': chunk_ids,
                'scores': scores,
                'num_chunks_used': len(retrieved_chunks)
            }
            
            return results
        
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    def get_processing_stats(self) -> dict:
        """
        Get current processing statistics
        
        Returns:
            dict: Processing statistics
        """
        return {
            'pdf_processed': self.pdf_processed,
            'text_length': len(self.pdf_text) if self.pdf_text else 0,
            'num_chunks': len(self.chunks),
            'has_index': self.vector_store.index is not None
        }


def main():
    """
    Main function for testing the pipeline
    """
    bot = PDFQABot()
    print("PDF QA Bot initialized. Use streamlit_app.py for web interface.")


if __name__ == "__main__":
    main()