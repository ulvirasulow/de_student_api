# AZTU_Student_API

A simple REST API for managing students with FastAPI, SQLite and Pydantic.

## Setup

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

- API: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs


## Project structure

```
AZTU_Student_API/
├── main.py          # API endpoints
├── models.py        # Pydantic schemas
├── database.py      # SQLite connection and schema
├── requirements.txt # Python dependencies
├── README.md        # Documentation
└── .gitignore
```

The database is generated at runtime.
