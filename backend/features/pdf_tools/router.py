from fastapi import APIRouter

from features.pdf_tools.schemas import PDFItem, PDFResponse

router = APIRouter()


@router.get("/")
def get_all_pdf():
    return{
        "tools": [
            "PDF Merger",
            "PDF Splitter",
            "Text Extractor",
            "Watermark Adder",
            "PDF Password Protector"
        ]
    }

@router.get("/{filename}", response_model=PDFResponse)
def get_pdf(filename: str):
    ext = filename.split(".")[-1]
    if ext.endswith("pdf"):
        return PDFResponse(
            filename=filename,
            pages=0,
            size_mb=0.0
        )
    return None

@router.post("/")
def send_pdf(file: PDFItem):
    ext = file.filename.split(".")[-1]
    if ext.endswith("pdf"):
        return {
            "received": file.filename,
            "owner": file.owner,
            "pages": file.pages
        }
    return None


@router.delete("/{pdfname}")
def delete_files(pdfname: str):
    return{
        "Message": f"Deleted {pdfname}"
    }