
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

        return {
            "filename": file.filename,
            "original_rows": original_rows,
            "cleaned_rows": len(cleaned_df),
            "removed_rows": original_rows - len(cleaned_df),
            "analytics": analytics,
            "message": "CSV analyzed successfully!"
        }

    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
