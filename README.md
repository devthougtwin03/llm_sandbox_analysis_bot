# LLM Sandbox CSV Analysis Bot

An AI-powered CSV analysis application that allows users to upload CSV files and ask questions in natural language. It uses Gemini to generate SQL queries and Python visualization code, DuckDB to analyze large datasets, and Docker sandboxing to execute generated Python code securely.

## Features

- **CSV Upload:** Upload CSV files through a simple web interface.
- **Natural Language Queries:** Ask questions about your CSV data in plain English.
- **SQL Generation:** Gemini converts user questions into SQL queries.
- **Fast Data Analysis:** DuckDB executes SQL queries directly on CSV files.
- **Data Visualization:** Generate charts such as bar charts, line charts, and scatter plots.
- **Sandboxed Execution:** Execute AI-generated Python visualization code inside an isolated Docker container.

## Tech Stack

- **Backend:** Python, FastAPI
- **LLM:** Google Gemini API
- **Database Engine:** DuckDB
- **Sandbox:** Docker, llm-sandbox
- **Data Analysis:** Pandas
- **Visualization:** Matplotlib, Seaborn
- **Frontend:** HTML, CSS, JavaScript

## Project Workflow

1. User uploads a CSV file.
2. DuckDB reads the CSV file and provides its column information.
3. User asks a question in natural language.
4. Gemini generates an SQL query.
5. DuckDB executes the query and returns the results.
6. For visualization requests, Gemini generates Python code.
7. The generated Python code executes inside an isolated Docker sandbox.
8. The resulting chart is displayed on the webpage.

## Project Structure

```text
sandbox_learning/
│
├── main.py
├── gemini.py
├── duckdb_engine.py
├── sandbox.py
├── Dockerfile
├── requirements.txt
├── .env
├── .gitignore
│
├── static/
│   └── index.html
│
└── uploads/
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone git@github.com:devthougtwin03/llm_sandbox_analysis_bot.git
cd llm_sandbox_analysis_bot
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

### 5. Build the Docker sandbox image

```bash
docker build -t csv-analysis-sandbox .
```

### 6. Run the application

```bash
python -m uvicorn main:app --reload
```

Open the application at:

```text
http://127.0.0.1:8000
```

## Security

AI-generated Python visualization code runs inside a Docker sandbox with restrictions such as:

- Network access disabled.
- Memory limits.
- Process limits.
- Linux capabilities dropped.
- No-new-privileges security option.

The sandbox is intended to isolate generated Python code from the host environment.

## Future Improvements

- Support more file formats.
- Improve handling of very large datasets.
- Add more visualization options.
- Improve sandbox security and resource management.

---

**Note:** Never commit your `.env` file or expose your Gemini API key publicly.
