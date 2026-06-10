from fastapi import APIRouter

from features.spreadsheet_tools.schemas import SpreadsheetItem, SpreadsheetResponse

router = APIRouter()


@router.get("/")
def get_all_spreadsheets():
    return{
        "tools": [
            "CSV Merger",
            "Data Cleaner",
            "Data Validator",
            "Excel Report Generator",
        ]
    }

@router.get("/{filename}", response_model=SpreadsheetResponse)
def get_spreadsheet(filename: str):
    ext = filename.split(".")[-1]
    if ext.endswith("csv") or ext.endswith("xlsx"):
        return SpreadsheetResponse(
            filename=filename,
            extension=ext,
            rows=0,
            columns=0
        )
    return None

@router.post("/")
def send_spreadsheet(file: SpreadsheetItem):
    ext = file.filename.split(".")[-1]
    if ext.endswith("csv") or ext.endswith("xlsx"):
        return {
            "received": file.filename,
            "owner": file.owner,
            "rows": file.rows,
            "columns": file.columns
        }
    return None


@router.delete("/{spreadsheetname}")
def delete_files(spreadsheetname: str):
    return{
        "Message": f"Deleted {spreadsheetname}"
    }