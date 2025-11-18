"""
FAISS Vector Store Module
Handles vector indexing and similarity search using FAISS
"""

import faiss
import numpy as np
from typing import List, Dict, Tuple
import pickle
import os


class FAISSVectorStore:
    """
    FAISS-based vector store for similarity search
    """
    
    def __init__(self, embedding_dim: int = 384):
        """
        Initialize FAISS vector store
        
        Args:
            embedding_dim (int): Dimension of embeddings (384 for all-MiniLM-L6-v2)
        """
        self.embedding_dim = embedding_dim
        self.index = None
        self.chunks = []
        self.embeddings = None
    
    def build_faiss_index(self, embeddings: np.ndarray, chunks: List[Dict[str, str]]):
        """
        Build FAISS index from embeddings
        
        Args:
            embeddings (np.ndarray): Matrix of embeddings
            chunks (List[Dict[str, str]]): Corresponding text chunks
        """
        try:
            # Ensure embeddings are float32 (required by FAISS)
            embeddings = embeddings.astype(np.float32)
            
            # Update embedding dimension based on actual embeddings
            self.embedding_dim = embeddings.shape[1]
            
            # Create FAISS index (using L2 distance)
            self.index = faiss.IndexFlatL2(self.embedding_dim)
            
            # Add vectors to index
            self.index.add(embeddings)
            
            # Store chunks and embeddings for retrieval
            self.chunks = chunks
            self.embeddings = embeddings
            
        except Exception as e:
            raise
    
    def search_index(self, query_embedding: np.ndarray, k: int = 5) -> Tuple[List[str], List[Dict[str, str]], List[float]]:
        """
        Search FAISS index for similar vectors
        
        Args:
            query_embedding (np.ndarray): Query embedding vector
            k (int): Number of top results to return
            
        Returns:
            Tuple[List[str], List[Dict[str, str]], List[float]]: 
                - List of chunk IDs
                - List of matched chunks
                - List of similarity scores
        """
        if self.index is None:
            raise ValueError("FAISS index not built. Call build_faiss_index first.")
        
        try:
            # Ensure query embedding is float32 and 2D
            query_embedding = query_embedding.astype(np.float32)
            if query_embedding.ndim == 1:
                query_embedding = query_embedding.reshape(1, -1)
            
            # Search index
            distances, indices = self.index.search(query_embedding, k)
            
            # Extract results
            chunk_ids = []
            matched_chunks = []
            scores = []
            
            for i, idx in enumerate(indices[0]):
                if idx < len(self.chunks):  # Valid index
                    chunk = self.chunks[idx]
                    chunk_ids.append(chunk['id'])
                    matched_chunks.append(chunk)
                    # Convert L2 distance to similarity score (lower distance = higher similarity)
                    scores.append(float(distances[0][i]))
            
            return chunk_ids, matched_chunks, scores
        
        except Exception as e:
            raise
    
    def save_index(self, filepath: str):
        """
        Save FAISS index and metadata to disk
        
        Args:
            filepath (str): Path to save the index
        """
        try:
            # Save FAISS index
            faiss.write_index(self.index, f"{filepath}.faiss")
            
            # Save metadata (chunks and embeddings)
            metadata = {
                'chunks': self.chunks,
                'embeddings': self.embeddings,
                'embedding_dim': self.embedding_dim
            }
            
            with open(f"{filepath}.pkl", 'wb') as f:
                pickle.dump(metadata, f)
            
        except Exception as e:
            raise
    
    def load_index(self, filepath: str):
        """
        Load FAISS index and metadata from disk
        
        Args:
            filepath (str): Path to load the index from
        """
        try:
            # Load FAISS index
            self.index = faiss.read_index(f"{filepath}.faiss")
            
            # Load metadata
            with open(f"{filepath}.pkl", 'rb') as f:
                metadata = pickle.load(f)
            
            self.chunks = metadata['chunks']
            self.embeddings = metadata['embeddings']
            self.embedding_dim = metadata['embedding_dim']
            
        except Exception as e:
            raise


# Convenience functions for backward compatibility
def build_faiss_index(embeddings: np.ndarray) -> faiss.Index:
    """
    Build FAISS index from embeddings (simple version)
    
    Args:
        embeddings (np.ndarray): Matrix of embeddings
        
    Returns:
        faiss.Index: FAISS index
    """
    embeddings = embeddings.astype(np.float32)
    embedding_dim = embeddings.shape[1]
    
    index = faiss.IndexFlatL2(embedding_dim)
    index.add(embeddings)
    
    return index


def search_index(query_embedding: np.ndarray, index: faiss.Index, chunks: List[Dict[str, str]], k: int = 5) -> Tuple[List[str], List[str]]:
    """
    Search FAISS index (simple version)
    
    Args:
        query_embedding (np.ndarray): Query embedding
        index (faiss.Index): FAISS index
        chunks (List[Dict[str, str]]): Text chunks
        k (int): Number of results
        
    Returns:
        Tuple[List[str], List[str]]: Chunk IDs and texts
    """
    query_embedding = query_embedding.astype(np.float32)
    if query_embedding.ndim == 1:
        query_embedding = query_embedding.reshape(1, -1)
    
    distances, indices = index.search(query_embedding, k)
    
    chunk_ids = []
    chunk_texts = []
    
    for idx in indices[0]:
        if idx < len(chunks):
            chunk = chunks[idx]
            chunk_ids.append(chunk['id'])
            chunk_texts.append(chunk['text'])
    
    return chunk_ids, chunk_texts