# processors/pdf_extractor.py

from pypdf import PdfReader
import io


class PDFExtractionError(Exception):
    """Raised when text cannot be extracted from a PDF."""
    pass


def extract_text_from_pdf(file_bytes: bytes) -> str:
    """
    Extracts text from a PDF file.

    Args:
        file_bytes (bytes): Raw bytes of the uploaded PDF file

    Returns:
        str: Extracted text content
    """

    try:
        pdf_stream = io.BytesIO(file_bytes)
        reader = PdfReader(pdf_stream)
    except Exception as e:
        raise PDFExtractionError(f"Invalid PDF file: {str(e)}")

    extracted_text = []

    for page_number, page in enumerate(reader.pages, start=1):
        try:
            text = page.extract_text()
            if text:
                extracted_text.append(text)
        except Exception:
            continue

    if not extracted_text:
        raise PDFExtractionError("No extractable text found in PDF.")

    return "\n".join(extracted_text)
