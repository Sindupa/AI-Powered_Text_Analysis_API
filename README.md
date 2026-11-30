# AI-Powered Text Analysis API

A simple REST API built with Python and Flask that analyses user-submitted text using NLP techniques. It provides sentiment analysis, keyword extraction, and text summarization, and stores analysis results in an SQLite database.

## Features

- **Sentiment Analysis:** Identifies text as Positive, Negative, or Neutral using VADER.
- **Keyword Extraction:** Extracts important keywords from text using YAKE.
- **Text Summarization:** Generates short summaries using the LSA algorithm from Sumy.
- **Analysis History:** Stores previous analysis results in an SQLite database.
- **Input Validation:** Validates JSON requests and text input.
- **Error Handling:** Handles invalid requests and database errors.
- **Automated Testing:** Includes API tests using Pytest.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | REST API development |
| SQLite | Database |
| VADER | Sentiment analysis |
| YAKE | Keyword extraction |
| Sumy | Text summarization |
| Pytest | Automated testing |
| Postman | API testing |

## Project Structure

```text
AI-Powered_Text_Analysis_API/
│
├── app/
│   ├── __init__.py
│   ├── routes.py
│   ├── database.py
│   └── nlp.py
│
├── tests/
│   └── test_api.py
│
├── .gitignore
├── requirements.txt
├── README.md
└── run.py
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Sindupa/AI-Powered_Text_Analysis_API.git
```

```bash
cd AI-Powered_Text_Analysis_API
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Download NLTK resources

Download the required NLTK tokenizer resource:

```bash
python -c "import nltk; nltk.download('punkt_tab')"
```

## Running the API

Start the Flask application:

```bash
python run.py
```

The API will be available at:

```text
http://127.0.0.1:5000
```

## API Endpoints

### 1. Analyze Text

**Endpoint:** `POST /analyze`

Analyses the submitted text and returns sentiment, keywords, and a summary. The analysis results are also stored in the SQLite database.

**Request Body:**

```json
{
    "text": "Artificial intelligence is changing the world by improving technology and solving real-world problems."
}
```

**Example Response:**

```json
{
    "id": 1,
    "sentiment": "Positive",
    "keywords": [
        "Artificial intelligence",
        "real-world problems",
        "technology"
    ],
    "summary": "Artificial intelligence is changing the world by improving technology and solving real-world problems."
}
```

**Status Codes:**

- `200` – Analysis successful.
- `400` – Invalid request or input.
- `500` – Internal server error.

**Input Validation:**

- Text is required.
- Empty text is not allowed.
- Maximum text length is 5,000 characters.
- Requests must use JSON format.

### 2. Get Analysis History

**Endpoint:** `GET /history`

Retrieves previously stored text analysis results from the SQLite database.

**Example Response:**

```json
{
    "total": 1,
    "history": [
        {
            "id": 1,
            "original_text": "Artificial intelligence is changing the world.",
            "sentiment": "Positive",
            "keywords": [
                "Artificial intelligence",
                "technology"
            ],
            "summary": "Artificial intelligence is changing the world.",
            "created_at": "2026-11-30 10:00:00"
        }
    ]
}
```

### 3. Health Check

**Endpoint:** `GET /health`

Checks whether the API and its SQLite database connection are working.

**Example Response:**

```json
{
    "status": "healthy",
    "database": "connected"
}
```

**Status Codes:**

- `200` – API and database are healthy.
- `500` – Database connection failed.

## AI / NLP Approach

This project uses existing NLP algorithms and libraries instead of training a custom machine learning model.

### 1. Sentiment Analysis – VADER

VADER (Valence Aware Dictionary and sEntiment Reasoner) analyses the emotional tone of text.

It uses a compound sentiment score to classify text:

- Positive: Compound score >= 0.05
- Negative: Compound score <= -0.05
- Neutral: Otherwise

### 2. Keyword Extraction – YAKE

YAKE (Yet Another Keyword Extractor) identifies important keywords from text.

It uses statistical features of the text to identify relevant words and phrases without requiring a pre-trained model.

### 3. Text Summarization – Sumy

Sumy is used for extractive text summarization.

This project uses the Latent Semantic Analysis (LSA) algorithm to identify important sentences and generate a short summary.

## Database

The project uses SQLite to store analysis history.

The `analysis_history` table contains:

| Column | Description |
|---|---|
| id | Unique analysis ID |
| original_text | Original submitted text |
| sentiment | Sentiment result |
| keywords | Extracted keywords stored as JSON |
| summary | Generated summary |
| created_at | Analysis timestamp |

SQL parameterized queries are used when inserting data into the database.

## Automated Testing

The project uses Pytest to test API functionality.

Run the tests using:

```bash
pytest -v
```

### Test Cases

1. `test_health_endpoint` – Checks whether the health endpoint returns HTTP 200.
2. `test_analyze_endpoint` – Checks whether text analysis works and returns the expected response fields.
3. `test_analyze_empty_text` – Checks whether the API rejects empty text with HTTP 400.

## API Testing with Postman

All three API endpoints were tested using Postman to verify their functionality and responses.

## Author

**Sindupa Ekanayake**

GitHub: https://github.com/Sindupa
