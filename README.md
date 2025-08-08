# HackRx 6.0 - Bajaj Finserv Health

## Problem Statement
Build an AI-powered document Q&A system that can answer questions about insurance policy documents using RAG (Retrieval-Augmented Generation) approach.

## Tech Stack
- **Backend**: FastAPI
- **Vector Database**: Pinecone
- **LLM**: GPT-4
- **Database**: PostgreSQL
- **Deployment**: Vercel/Railway/Heroku

## API Requirements

### Endpoint
```
POST /hackrx/run
```

### Authentication
```
Authorization: Bearer <api_key>
```

### Request Format
```json
{
    "documents": "https://hackrx.blob.core.windows.net/assets/policy.pdf?sv=2023-01-03&st=2025-07-04T09%3A11%3A24Z&se=2027-07-05T09%3A11%3A00Z&sr=b&sp=r&sig=N4a9OU0w0QXO6AOIBiu4bpl7AXvEZogeT%2FjUHNO7HzQ%3D",
    "questions": [
        "What is the grace period for premium payment under the National Parivar Mediclaim Plus Policy?",
        "What is the waiting period for pre-existing diseases (PED) to be covered?"
    ]
}
```

### Response Format
```json
{
    "answers": [
        "A grace period of thirty days is provided for premium payment after the due date to renew or continue the policy without losing continuity benefits.",
        "There is a waiting period of thirty-six (36) months of continuous coverage from the first policy inception for pre-existing diseases and their direct complications to be covered."
    ]
}
```

## Project Structure
```
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── document_processor.py
│   │   ├── vector_store.py
│   │   └── llm_service.py
│   └── utils/
│       ├── __init__.py
│       └── helpers.py
├── requirements.txt
├── .env.example
├── Dockerfile
└── README.md
```

## Setup Instructions

1. **Clone the repository**
2. **Install dependencies**: `pip install -r requirements.txt`
3. **Set up environment variables**: Copy `.env.example` to `.env` and fill in your API keys
4. **Run the application**: `uvicorn app.main:app --reload`

## Deployment
The application can be deployed on:
- Vercel
- Railway
- Heroku
- AWS/GCP/Azure
- Render
- DigitalOcean

## Evaluation Criteria
- **Accuracy**: Precision of query understanding and clause matching
- **Token Efficiency**: Optimized LLM token usage and cost-effectiveness
- **Latency**: Response speed and real-time performance
- **Reusability**: Code modularity and extensibility 