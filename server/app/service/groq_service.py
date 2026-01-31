from groq import Groq
from typing import List, Dict, Optional


class GroqService:
    """
    Groq AI Service - FREE open-source models with ultra-fast inference
    
    Available models (all FREE):
    - llama-3.3-70b-versatile (recommended)
    - llama-3.1-70b-versatile
    - mixtral-8x7b-32768
    - gemma2-9b-it
    """
    
    def __init__(self, api_key: str):
        self.client = Groq(api_key=api_key)
    
    async def chat_completion(
        self, 
        messages: List[Dict[str, str]], 
        model: str = "llama-3.3-70b-versatile",
        temperature: float = 0.7,
        max_tokens: Optional[int] = 1024
    ) -> str:
        """
        Send messages to Groq and get a response
        
        Args:
            messages: List of message dicts with 'role' and 'content'
            model: Groq model to use
            temperature: Sampling temperature
            max_tokens: Maximum tokens in response
            
        Returns:
            The assistant's response text
        """
        try:
            response = self.client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens,
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            raise Exception(f"Groq API error: {str(e)}")
    
    async def stream_chat_completion(
        self,
        messages: List[Dict[str, str]],
        model: str = "llama-3.3-70b-versatile",
        temperature: float = 0.7,
        max_tokens: Optional[int] = 1024
    ):
        """
        Stream responses from Groq
        
        Args:
            messages: List of message dicts with 'role' and 'content'
            model: Groq model to use
            temperature: Sampling temperature
            max_tokens: Maximum tokens in response
            
        Yields:
            Chunks of the response text
        """
        try:
            stream = self.client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens,
                stream=True
            )
            
            for chunk in stream:
                if chunk.choices[0].delta.content:
                    yield chunk.choices[0].delta.content
                    
        except Exception as e:
            raise Exception(f"Groq API error: {str(e)}")
