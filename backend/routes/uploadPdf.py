from fastapi import APIRouter, File, HTTPException, UploadFile

router = APIRouter(
    prefix="/pdf",
    tags=["PDF Upload"]
)

@router.post("/upload")
async def upload_pdf(file : UploadFile=File(...)):
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Please upload a PDF file")

    pdf_bytes = await file.read()

    print("Received file:", file.filename)
    print("Content type:", file.content_type)
    print("File size (bytes):", len(pdf_bytes))
    print("File size (bytes):", pdf_bytes)

    return {
        "message": "PDF received successfully!",
        "filename": file.filename,
        "size_bytes": len(pdf_bytes),
    }