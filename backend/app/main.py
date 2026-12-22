
from fastapi import FastAPI, UploadFile, File, HTTPException
import pandas as pd
import io
from app.processor import clean_activity_data

app = FastAPI(
    title="AI Digital Footprint Analyzer",
    description="Digital Activity Analysis API",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "AI Digital Footprint Analyzer API is running!",
        "status": "success"
    }


@app.post("/upload-csv")
async def upload_csv(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a CSV file."
        )

    content = await file.read()

    try:
        df = pd.read_csv(io.BytesIO(content))
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Invalid CSV file."
        )

    return {
        "filename": file.filename,
        "total_rows": len(df),
        "columns": list(df.columns),
        "message": "CSV uploaded successfully!"
    }
