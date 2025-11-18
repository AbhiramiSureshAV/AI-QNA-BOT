"""
GroqCloud LLM Module
Handles question answering using GroqCloud API
"""

import os
from groq import Groq
from typing import List, Dict


class GroqLLM:
    """
    GroqCloud LLM interface for question answering
    """
    
    def __init__(self, api_key: str = None, model: str = "llama-3.3-70b-versatile"):
        """
        Initialize GroqCloud client
        
        Args:
            api_key (str): GroqCloud API key
            model (str): Model name to use
        """
        self.api_key = api_key or os.getenv("GROQ_API_KEY")
        self.model = model
        
        if not self.api_key:
            raise ValueError("GROQ_API_KEY not found. Please set it in environment variables or pass it directly.")
        
        self.client = Groq(api_key=self.api_key)
    
    def generate_answer_groq(self, question: str, retrieved_chunks: List[Dict[str, str]]) -> str:
        """
        Generate answer using GroqCloud API with retrieved context
        
        Args:
            question (str): User question
            retrieved_chunks (List[Dict[str, str]]): Retrieved text chunks for context
            
        Returns:
            str: Generated answer with citations
        """
        try:
            # Prepare context from retrieved chunks
            context_parts = []
            for i, chunk in enumerate(retrieved_chunks, 1):
                context_parts.append(f"[{i}] {chunk['text']}")
            
            context = "\n\n".join(context_parts)
            
            # Create system prompt
            system_prompt = """You are a helpful AI assistant that answers questions based on provided context. 

IMPORTANT RULES:
1. Answer ONLY based on the provided context
2. Include citations [1], [2], etc. for each piece of information you use
3. If the context doesn't contain enough information to answer the question, say so
4. Be concise but comprehensive
5. Always include relevant citations in your answer

Format your citations like this: "According to the document [1], the main point is..."
"""
            
            # Create user prompt
            user_prompt = f"""Context:
{context}

Question: {question}

Please provide a detailed answer based on the context above, including proper citations [1], [2], etc."""
            
            # Make API call to GroqCloud
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.1,
                max_tokens=1024,
                top_p=1,
                stream=False
            )
            
            answer = response.choices[0].message.content
            return answer
        
        except Exception as e:
            raise
    
    def generate_simple_answer(self, question: str, context: str) -> str:
        """
        Generate answer with simple context string
        
        Args:
            question (str): User question
            context (str): Context text
            
        Returns:
            str: Generated answer
        """
        try:
            system_prompt = """You are a helpful AI assistant. Answer the question based on the provided context. 
If the context doesn't contain enough information, say so clearly."""
            
            user_prompt = f"""Context: {context}

Question: {question}

Answer:"""
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.1,
                max_tokens=512
            )
            
            return response.choices[0].message.content
        
        except Exception as e:
            raise


# Convenience function for backward compatibility
def generate_answer_groq(question: str, retrieved_chunks: List[Dict[str, str]], api_key: str = None) -> str:
    """
    Generate answer using GroqCloud (convenience function)
    
    Args:
        question (str): User question
        retrieved_chunks (List[Dict[str, str]]): Retrieved chunks
        api_key (str): Optional API key
        
    Returns:
        str: Generated answer
    """
    llm = GroqLLM(api_key=api_key)
    return llm.generate_answer_groq(question, retrieved_chunks)