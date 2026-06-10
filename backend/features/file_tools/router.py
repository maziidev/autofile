from fastapi import APIRouter

from features.file_tools.schemas import FileItem, FileResponse

router = APIRouter()



@router.get("/")
def get_category(category: str = "all", limit: int = 10):
    return{
        "files": [],
        "category": category,
        "limit": limit
    }

@router.post("/")
def send_files(file: FileItem):
    return{
        "received": file.filename,
        "category": file.category,
        "size_mb": f"{file.size_mb}mb",
        "owner": file.owner
    }

@router.get("/{filename}", response_model=FileResponse)
def get_file(filename: str):
    ext = filename.split(".")[-1]
    return FileResponse(
        filename= filename,
        extension=ext,
        category="unknown"
    )

@router.delete("/{filename}")
def delete_files(filename: str):
    return{
        "Message": f"Deleted {filename}"
    }