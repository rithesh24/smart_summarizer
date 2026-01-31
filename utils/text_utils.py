MIN_TEXT_LENGTH = 50
MAX_TEXT_LENGTH = 8000

class TextValidationError(Exception):
    """Custom exception for invalid input text."""
    pass


def clean_text(text: str) -> str:
    """
    Cleans and validates input text before sending to the LLM.

    Steps:
    - Check empty input
    - Normalize whitespace
    - Normalize line breaks
    - Enforce length constraints

    Returns:
        Cleaned text (str)

    Raises:
        TextValidationError: if input is invalid
    """
    
    if not text or not text.strip():
        raise TextValidationError("Input text is empty")
    
    cleaned_text = text.strip()
    
    cleaned_text = cleaned_text.replace("\r\n", "\n").replace("\r", "\n")
    
    while "\n\n\n" in cleaned_text:
        cleaned_text = cleaned_text.replace("\n\n\n","\n\n")
    
    text_length = len(cleaned_text)
    
    if text_length < MIN_TEXT_LENGTH:
        raise TextValidationError(
            f"Text is too short({text_length}chars)."
            f"minimum required is {MIN_TEXT_LENGTH} characters."
        )
        
    if text_length > MAX_TEXT_LENGTH:
        raise TextValidationError(
            f"Text is too long ({text_length} chars). "
            f"Maximum allowed is {MAX_TEXT_LENGTH} characters."
        )

    return cleaned_text
        
      