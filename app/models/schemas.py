from pydantic import BaseModel, Field
from typing import List, Optional

class HackRxRequest(BaseModel):
    documents: str = Field(..., description="URL to the document to be processed")
    questions: List[str] = Field(..., description="List of questions to be answered")

class HackRxResponse(BaseModel):
    answers: List[str] = Field(..., description="List of answers corresponding to the questions")

class HealthResponse(BaseModel):
    status: str = Field(default="healthy", description="Health status of the service")
    version: str = Field(description="Application version")
    model: str = Field(description="LLM model being used")

class ErrorResponse(BaseModel):
    error: str = Field(..., description="Error message")
    detail: Optional[str] = Field(None, description="Detailed error information") 