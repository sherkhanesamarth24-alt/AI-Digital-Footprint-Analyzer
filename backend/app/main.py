
from fastapi import FastAPI, UploadFile, File, HTTPException
import pandas as pd
import io
from app.services.privacy import check_privacy_awareness
from app.services.insights import generate_insights
from app.processor import clean_activity_data
from app.analytics import analyze_website_usage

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

        original_rows = len(df)

        cleaned_df = clean_activity_data(df)

        analytics = analyze_website_usage(cleaned_df)
        insights = privacy_suggestions = check_privacy_awareness(cleaned_df)
        return {
            "filename": file.filename,
            "original_rows": original_rows,
            "cleaned_rows": len(cleaned_df),
            "removed_rows": original_rows - len(cleaned_df),
            "analytics": analytics,
            "insights": insights,
            "privacy_suggestions": privacy_suggestions,
            "message": "CSV analyzed successfully!"
        }

    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
