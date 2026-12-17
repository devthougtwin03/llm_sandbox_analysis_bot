
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

client = genai.Client(api_key=API_KEY)


def generate_sql(question, columns):

    prompt = f"""
You are a DuckDB SQL expert.

The CSV data is available as a table named uploaded_data.

Available columns:
{columns}

User question:
{question}

Rules:
1. Generate only a SELECT query.
2. Use only the available columns.
3. Use the table uploaded_data.
4. Do not generate INSERT, UPDATE, DELETE, DROP or other commands.
5. Return only SQL. No markdown or explanation.
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text.strip()


def generate_python(question, columns):

    prompt = f"""
You are a Python data visualization expert.

The uploaded CSV is available inside the sandbox as a pandas DataFrame
named df.

Available columns:
{columns}

User request:
{question}

Rules:
1. Use pandas, matplotlib, and seaborn.
2. Use only the available columns.
3. Generate Python code only.
4. Do not read any other files.
5. Save the chart as /tmp/chart.png.
6. Use matplotlib.use("Agg").
7. Do not use plt.show().
8. Do not print explanations.
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    code = response.text.strip()

    # Remove Markdown code fences
    if code.startswith("```"):
        code = code.split("\n", 1)[1]

    if code.endswith("```"):
        code = code.rsplit("```", 1)[0]

    return code.strip()