"""
Embedding Generation Module
Simple TF-IDF based embeddings to avoid dependency conflicts
"""

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from typing import List, Dict


class EmbeddingGenerator:
    """
    Simple TF-IDF based embedding generator
    """
    
    def __init__(self, max_features: int = 1000):
        """
        Initialize the embedding generator
        
        Args:
            max_features (int): Maximum number of features for TF-IDF
        """
        self.max_features = max_features
        self.vectorizer = TfidfVectorizer(
            max_features=max_features,
            stop_words='english',
            ngram_range=(1, 2),
            lowercase=True
        )
        self.is_fitted = False

    
    def generate_embeddings(self, chunks: List[Dict[str, str]]) -> np.ndarray:
        """
        Generate TF-IDF embeddings for text chunks
        
        Args:
            chunks (List[Dict[str, str]]): List of text chunks with IDs
            
        Returns:
            np.ndarray: Matrix of embeddings (n_chunks x embedding_dim)
        """
        if not chunks:
            return np.array([])
        
        try:
            # Extract text from chunks
            texts = [chunk['text'] for chunk in chunks]
            
            # Fit and transform texts
            embeddings = self.vectorizer.fit_transform(texts)
            self.is_fitted = True
            
            # Convert to dense numpy array
            embeddings_dense = embeddings.toarray().astype(np.float32)
            
            return embeddings_dense
        
        except Exception as e:
            raise
    
    def generate_query_embedding(self, query: str) -> np.ndarray:
        """
        Generate embedding for a single query
        
        Args:
            query (str): Query text
            
        Returns:
            np.ndarray: Query embedding vector
        """
        try:
            if not self.is_fitted:
                raise ValueError("Vectorizer not fitted. Call generate_embeddings first.")
            
            embedding = self.vectorizer.transform([query])
            return embedding.toarray()[0].astype(np.float32)
        
        except Exception as e:
            raise


# Global instance for reuse
_embedding_generator = None


def get_embedding_generator() -> EmbeddingGenerator:
    """
    Get or create global embedding generator instance
    
    Returns:
        EmbeddingGenerator: Singleton embedding generator
    """
    global _embedding_generator
    if _embedding_generator is None:
        _embedding_generator = EmbeddingGenerator()
    return _embedding_generator