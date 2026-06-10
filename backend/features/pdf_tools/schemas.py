from pydantic import BaseModel


class PDFItem(BaseModel):
    filename: str
    pages: int
    owner: str


class PDFResponse(BaseModel):
    filename: str
    pages: int
    size_mb: float