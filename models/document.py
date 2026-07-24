from pydantic import BaseModel, Field


class Document(BaseModel):
    filename: str = Field(..., description="Original filename")
    file_type: str = Field(..., description="File extension")
    source: str = Field(..., description="pdf/docx/txt/ocr")
    page: int = Field(..., description="Page number")
    upload_order: int = Field(..., description="Upload sequence")
    text: str = Field(..., description="Extracted text")