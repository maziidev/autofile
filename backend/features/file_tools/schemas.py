from pydantic import BaseModel


class FileItem(BaseModel):
    filename: str
    category: str
    size_mb: float
    owner: str


class FileResponse(BaseModel):
    filename: str
    extension: str
    category: str