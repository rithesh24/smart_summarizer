import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage



class LLMClientError(Exception):
    """Raised when LLM call fails."""
    pass

load_dotenv()


def get_llm_client() -> ChatGroq:
    """
    Initializes and returns the LLM client.
    """
    
    api_key = os.getenv("GROQ_API_KEY")
    
    if not api_key:
        raise LLMClientError("GROQ_API_KEY not found in environment variables.")
    
    
    try:
        llm = ChatGroq (
            model="llama-3.1-8b-instant",
            temperature=0.2
            
        )
        return llm
    except Exception as e:
        raise LLMClientError(f"Failed to initialize LLM client: {str(e)}")
    


def call_llm(prompt: str) -> str:
    """
    Sends prompt to the LLM and returns raw response text.

    Args:
        prompt (str): Fully constructed prompt

    Returns:
        str: Raw LLM response
    """
    
    if not prompt or not prompt.strip() :
        raise LLMClientError ("Prompt is Empty")
    
    try:
        llm = get_llm_client()
        response = llm.invoke([HumanMessage(content=prompt)])
        
        
        if not response or not response.content:
            raise LLMClientError("Empty respponse from LLM.")
        return response.content.strip()
    
    
    except Exception as e:
        raise LLMClientError(f"LLM call failed: {str(e)}")
            
            






