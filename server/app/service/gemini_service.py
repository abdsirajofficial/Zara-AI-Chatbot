import google.generativeai as genai
from typing import List, Dict, Optional


class GeminiService:
    def __init__(self, api_key: str):
        genai.configure(api_key=api_key)
        self.client = genai
    
    async def chat_completion(
        self, 
        messages: List[Dict[str, str]], 
        model: str = "gemini-pro",
        temperature: float = 0.7,
        max_tokens: Optional[int] = None
    ) -> str:
        """
        Send messages to Google Gemini and get a response
        
        Args:
            messages: List of message dicts with 'role' and 'content'
            model: Gemini model to use
            temperature: Sampling temperature
            max_tokens: Maximum tokens in response
            
        Returns:
            The assistant's response text
        """
        try:
            # Initialize the model
            gemini_model = genai.GenerativeModel(model)
            
            # Convert conversation history to Gemini format
            chat_history = []
            prompt = ""
            
            for msg in messages:
                role = msg['role']
                content = msg['content']
                
                if role == 'system':
                    # Gemini doesn't have a system role, prepend to first user message
                    prompt = f"System: {content}\n\n"
                elif role == 'user':
                    if prompt:
                        prompt += content
                    else:
                        chat_history.append({
                            'role': 'user',
                            'parts': [content]
                        })
                elif role == 'assistant':
                    chat_history.append({
                        'role': 'model',
                        'parts': [content]
                    })
            
            # Start chat with history
            chat = gemini_model.start_chat(history=chat_history[:-1] if len(chat_history) > 1 else [])
            
            # Get the last user message
            last_message = messages[-1]['content'] if messages else prompt
            if messages and messages[-1]['role'] == 'user':
                last_message = messages[-1]['content']
            
            # Generate response
            response = chat.send_message(
                last_message,
                generation_config=genai.GenerationConfig(
                    temperature=temperature,
                    max_output_tokens=max_tokens,
                )
            )
            
            return response.text
            
        except Exception as e:
            raise Exception(f"Gemini API error: {str(e)}")
    
    async def stream_chat_completion(
        self,
        messages: List[Dict[str, str]],
        model: str = "gemini-pro",
        temperature: float = 0.7,
    ):
        """
        Stream responses from Gemini
        
        Args:
            messages: List of message dicts with 'role' and 'content'
            model: Gemini model to use
            temperature: Sampling temperature
            
        Yields:
            Chunks of the response text
        """
        try:
            # Initialize the model
            gemini_model = genai.GenerativeModel(model)
            
            # Convert conversation history
            chat_history = []
            
            for i, msg in enumerate(messages[:-1]):  # Exclude last message
                role = msg['role']
                content = msg['content']
                
                if role == 'user':
                    chat_history.append({
                        'role': 'user',
                        'parts': [content]
                    })
                elif role == 'assistant':
                    chat_history.append({
                        'role': 'model',
                        'parts': [content]
                    })
            
            # Start chat with history
            chat = gemini_model.start_chat(history=chat_history)
            
            # Get the last user message
            last_message = messages[-1]['content']
            
            # Stream response
            response = chat.send_message(
                last_message,
                generation_config=genai.GenerationConfig(
                    temperature=temperature,
                ),
                stream=True
            )
            
            for chunk in response:
                if chunk.text:
                    yield chunk.text
                    
        except Exception as e:
            raise Exception(f"Gemini API error: {str(e)}")
