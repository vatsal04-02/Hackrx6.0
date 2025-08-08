import hashlib
import time
from typing import Dict, Any
import logging

logger = logging.getLogger(__name__)

def generate_request_id() -> str:
    """Generate a unique request ID"""
    timestamp = str(int(time.time() * 1000))
    random_suffix = hashlib.md5(timestamp.encode()).hexdigest()[:8]
    return f"req_{timestamp}_{random_suffix}"

def validate_api_key(api_key: str, expected_key: str) -> bool:
    """Validate API key"""
    return api_key == expected_key

def format_response_time(start_time: float) -> float:
    """Format response time in seconds"""
    return round(time.time() - start_time, 3)

def sanitize_text(text: str) -> str:
    """Sanitize text for safe processing"""
    if not text:
        return ""
    
    # Remove potentially harmful characters
    sanitized = text.replace('\x00', '').replace('\r', ' ').replace('\n', ' ')
    # Remove extra whitespace
    sanitized = ' '.join(sanitized.split())
    return sanitized

def create_error_response(error: str, detail: str = None) -> Dict[str, Any]:
    """Create standardized error response"""
    response = {"error": error}
    if detail:
        response["detail"] = detail
    return response

def log_request_info(request_id: str, endpoint: str, method: str, **kwargs):
    """Log request information"""
    logger.info(f"Request {request_id}: {method} {endpoint} - {kwargs}")

def log_response_info(request_id: str, status_code: int, response_time: float):
    """Log response information"""
    logger.info(f"Response {request_id}: {status_code} - {response_time}s") 