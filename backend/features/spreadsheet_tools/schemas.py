from pydantic import BaseModel


class SpreadsheetItem(BaseModel):
    filename: str
    rows: int
    columns: int
    owner: str


class SpreadsheetResponse(BaseModel):
    filename: str
    extension: str
    rows: int
    columns: int