from fastapi import FastAPI
from features.file_tools.router import router as file_router
from features.pdf_tools.router import router as pdf_router
from features.spreadsheet_tools.router import router as spreadsheet_router

app = FastAPI(
    title="Autofile",
    description="Automate your files, spreadsheets, PDFs and documents.",
    version="1.0.0"
)


app.include_router(file_router, prefix="/files", tags=["File Tools"])
app.include_router(pdf_router, prefix="/pdfs", tags=["PDF Tools"])
app.include_router(spreadsheet_router, prefix="/spreadsheet", tags=["Spreadsheet Tools"])

@app.get("/")
def home():
    return {
        "message": "Welcome to AutoFile"
    }

@app.get("/health")
def health():
    return{"status": "healthy"}



