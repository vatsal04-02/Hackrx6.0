from fastapi import FastAPI, HTTPException, Depends, Header
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import time
import logging
from typing import Optional

from app.config import settings
from app.models.schemas import HackRxRequest, HackRxResponse, HealthResponse, ErrorResponse
from app.services.document_processor import DocumentProcessor
from app.services.vector_store import VectorStore
from app.services.llm_service import LLMService
from app.utils.helpers import (
    generate_request_id, 
    validate_api_key, 
    format_response_time,
    log_request_info,
    log_response_info,
    create_error_response
)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="AI-powered Document Q&A System for HackRx 6.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
document_processor = DocumentProcessor()
vector_store = VectorStore()
llm_service = LLMService()

async def verify_api_key(authorization: Optional[str] = Header(None)):
    """Verify API key from Authorization header"""
    if not authorization:
        raise HTTPException(status_code=401, detail="Authorization header required")
    
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Invalid authorization format")
    
    api_key = authorization.replace("Bearer ", "")
    if not validate_api_key(api_key, settings.API_KEY):
        raise HTTPException(status_code=401, detail="Invalid API key")
    
    return api_key

@app.get("/", response_model=HealthResponse)
async def root():
    """Health check endpoint"""
    return HealthResponse(
        status="healthy",
        version=settings.APP_VERSION,
        model=settings.LLM_MODEL
    )

@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return HealthResponse(
        status="healthy",
        version=settings.APP_VERSION,
        model=settings.LLM_MODEL
    )

@app.post("/hackrx/run", response_model=HackRxResponse)
async def hackrx_run(
    request: HackRxRequest,
    api_key: str = Depends(verify_api_key)
):
    """
    Main endpoint for HackRx 6.0 document Q&A system.
    
    This endpoint:
    1. Downloads and processes the document from the provided URL
    2. Creates embeddings and stores them in the vector database
    3. For each question, searches for relevant context
    4. Generates answers using GPT-4 with RAG approach
    5. Returns the answers in the required format
    """
    start_time = time.time()
    request_id = generate_request_id()
    
    try:
        # Log request
        log_request_info(
            request_id=request_id,
            endpoint="/hackrx/run",
            method="POST",
            document_url=request.documents,
            question_count=len(request.questions)
        )
        
        logger.info(f"Processing request {request_id} with {len(request.questions)} questions")
        
        # Step 1: Process document
        logger.info(f"Downloading and processing document: {request.documents}")
        document_chunks = await document_processor.process_document(request.documents)
        
        if not document_chunks:
            raise HTTPException(status_code=400, detail="Failed to process document")
        
        logger.info(f"Document processed into {len(document_chunks)} chunks")
        
        # Step 2: Store in vector database
        logger.info("Storing document chunks in vector database")
        await vector_store.store_documents(document_chunks)
        
        # Step 3: Generate answers for each question
        logger.info("Generating answers for questions")
        answers = []
        
        for i, question in enumerate(request.questions):
            logger.info(f"Processing question {i+1}/{len(request.questions)}: {question[:50]}...")
            
            # Search for relevant context
            similar_docs = await vector_store.search_similar(question, top_k=3)
            
            if not similar_docs:
                answer = "The information is not available in the provided document."
            else:
                # Extract context from similar documents
                context_texts = [doc['text'] for doc in similar_docs]
                
                # Generate answer using LLM
                answer = await llm_service.generate_answer(question, context_texts)
            
            answers.append(answer)
            logger.info(f"Generated answer for question {i+1}")
        
        # Calculate response time
        response_time = format_response_time(start_time)
        
        # Log response
        log_response_info(request_id, 200, response_time)
        
        logger.info(f"Request {request_id} completed successfully in {response_time}s")
        
        return HackRxResponse(answers=answers)
        
    except HTTPException:
        raise
    except Exception as e:
        error_msg = f"Error processing request: {str(e)}"
        logger.error(f"Request {request_id} failed: {error_msg}")
        
        response_time = format_response_time(start_time)
        log_response_info(request_id, 500, response_time)
        
        raise HTTPException(status_code=500, detail=error_msg)

@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """Global exception handler"""
    logger.error(f"Unhandled exception: {str(exc)}")
    return JSONResponse(
        status_code=500,
        content=create_error_response("Internal server error", str(exc))
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000) 