from services.prompt_templates import(
    EMAIL_PROMPT_TEMPLATE,
    ARTICLE_PROMPT_TEMPLATE,
    )

class UnsupportedDocumentTypeError(Exception):
    """Raised when an unsupported document type is requested."""
    pass

def get_prompt_template(doc_type:str)->str:
    """
    Returns the appropriate prompt template based on document type.

    Args:
        doc_type (str): Type of document selected by user

    Returns:
        str: Prompt template

    Raises:
        UnsupportedDocumentTypeError: if doc_type is not supported
    """
    
    if not doc_type :
        raise UnsupportedDocumentTypeError("Document type is not specified.")
    
    doc_type = doc_type.strip().lower()
    
    if doc_type == "email":
        return EMAIL_PROMPT_TEMPLATE
    
    if doc_type == "article" :
        return ARTICLE_PROMPT_TEMPLATE
    
    
    raise UnsupportedDocumentTypeError(
        f"Unsupported document type: '{doc_type}'"
    )
