
import os
import shutil
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, Response
from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel

from duckdb_engine import get_csv_info, run_query
from gemini import generate_sql,generate_python
from sandbox import CodeSandbox 

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Store the uploaded CSV path
current_csv = None


class Question(BaseModel):
    question: str

@app.get("/")
async def home():
    return FileResponse("static/index.html")
@app.post("/upload")
async def upload_csv(file: UploadFile = File(...)):
    global current_csv

    if not file.filename.endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a CSV file"
        )

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    current_csv = file_path

    columns = get_csv_info(current_csv)

    return {
        "message": "CSV uploaded successfully",
        "filename": file.filename,
        "columns": columns
    }


@app.post("/ask")
async def ask_question(data: Question):
    if current_csv is None:
        raise HTTPException(
            status_code=400,
            detail="Please upload a CSV first"
        )

    try:
        columns = get_csv_info(current_csv)

        sql = generate_sql(data.question, columns)

        result = run_query(current_csv, sql)

        return {
            "question": data.question,
            "sql": sql,
            "columns": result["columns"],
            "rows": result["rows"]
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/visualize")
async def visualize(data: Question):

    if current_csv is None:
        raise HTTPException(
            status_code=400,
            detail="Please upload a CSV first"
        )

    try:
        columns = get_csv_info(current_csv)

        # Ask Gemini to generate Python code
        python_code = generate_python(data.question, columns)

        # Execute code inside Docker sandbox
        with CodeSandbox() as sandbox:

            sandbox.upload_file(
                current_csv,
                "/sandbox/data.csv"
            )

            # Prepare DataFrame for Gemini's code
            setup_code = """
import pandas as pd
import matplotlib
matplotlib.use("Agg")

df = pd.read_csv("/sandbox/data.csv")
"""

            result = sandbox.execute(
                setup_code + "\n" + python_code
            )

            if result["status"] != "success":
                raise HTTPException(
                    status_code=500,
                    detail=result["error"]
                )

            # Download generated chart
            chart_path = "static/chart.png"

            sandbox.download_file(
                "/tmp/chart.png",
                chart_path
            )

            with open(chart_path, "rb") as image_file:
                image_bytes = image_file.read()

            return Response(
                content=image_bytes,
                media_type="image/png"
            )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
