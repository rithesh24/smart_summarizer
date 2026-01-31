from fastapi import FastAPI, HTTPException
from fastapi import UploadFile, File, Form
from processors.pdf_extractor import (
    extract_text_from_pdf,
    PDFExtractionError
)

from pydantic import BaseModel, Field
from typing import List,Literal,Union

from utils.text_utils import clean_text, TextValidationError
from services.prompt_router import (
    get_prompt_template,
    UnsupportedDocumentTypeError
)
from services.llm_client import call_llm, LLMClientError
from services.response_parser import (
    parse_llm_response,
    ResponseParsingError
)



app = FastAPI(
    title = "Smart AI Summarizer API",
    description="GenAI-powered document summarization service",
    version="1.0.0"
)


class summarizeRequest(BaseModel):
    doc_type: Literal["email","article"] = Field(
        ...,
        description="Type of document to summarize"
    )
    text: str = Field(...,
        min_length=1,
        description="Raw document text")
    
    
    
class EmailSummaryResponse(BaseModel):
    summary:str
    key_points:List[str]
    action_items:List[str]
    urgency_level:Literal["Low","Medium","High"]
    
    
class ArticleSummaryResponse(BaseModel):
    summary:str
    key_points:List[str]
    
    
SummaryResponse = Union[
    EmailSummaryResponse,
    ArticleSummaryResponse
]



@app.get("/health")
def health_check():
    return {"status": "ok"}



@app.post("/summarize",response_model=SummaryResponse)
def summarize(request: summarizeRequest):
    """
    Summarization endpoint (logic will be added next).
    """
    try:
        cleaned_text= clean_text(request.text)
        template = get_prompt_template(request.doc_type)
        prompt=template.format(input_text=cleaned_text)
        raw_response = call_llm(prompt)
        parsed = parse_llm_response(raw_response,request.doc_type)
        return parsed
    
    except TextValidationError as e:
        raise HTTPException(status_code=400,detail=str(e))
    
    except UnsupportedDocumentTypeError as e:
        raise HTTPException(status_code=400,detail=str(e))
    
    except LLMClientError as e:
        raise HTTPException(status_code=500,detail="LLM processing failed")
    
    except ResponseParsingError as e:
        raise HTTPException(status_code=500,detail="Invalid AI response format")
    
    except Exception as e:
        raise HTTPException(status_code=500,detail="Unexpected server error")
    
    
    
    
@app.get("/")
def root():
    return {"message": "Smart AI Summarizer API is running"}


# --------------------------------------------------
# PDF Summarization Endpoint (NEW, NON-BREAKING)
# --------------------------------------------------

@app.post("/summarize/file", response_model=SummaryResponse)
async def summarize_file(
    doc_type: Literal["email", "article"] = Form(...),
    file: UploadFile = File(...)
):
    try:
        # 1. Validate file type
        if not file.filename.lower().endswith(".pdf"):
            raise HTTPException(
                status_code=400,
                detail="Only PDF files are supported"
            )

        # 2. Read file bytes
        file_bytes = await file.read()

        if not file_bytes:
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is empty"
            )

        # 3. Extract text from PDF
        extracted_text = extract_text_from_pdf(file_bytes)

        # 4. Clean extracted text
        cleaned_text = clean_text(extracted_text)

        # 5. Get prompt template
        template = get_prompt_template(doc_type)

        # 6. Build prompt
        prompt = template.format(input_text=cleaned_text)

        # 7. Call LLM
        raw_response = call_llm(prompt)

        # 8. Parse JSON response
        parsed = parse_llm_response(raw_response, doc_type)

        return parsed

    except PDFExtractionError as e:
        raise HTTPException(status_code=500, detail=str(e))

    except TextValidationError as e:
        raise HTTPException(status_code=400, detail=str(e))

    except UnsupportedDocumentTypeError as e:
        raise HTTPException(status_code=400, detail=str(e))

    except LLMClientError:
        raise HTTPException(
            status_code=500,
            detail="LLM processing failed"
        )

    except ResponseParsingError:
        raise HTTPException(
            status_code=500,
            detail="Invalid AI response format"
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unexpected server error"
        )


    
    
    
