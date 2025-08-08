#!/usr/bin/env python3
"""
Test script for HackRx 6.0 API
"""

import requests
import json
import time

# Configuration
BASE_URL = "http://localhost:8000"
API_KEY = "your-api-key-here"  # Replace with your actual API key

def test_health_check():
    """Test health check endpoint"""
    print("Testing health check...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code == 200:
            print("✅ Health check passed")
            print(f"Response: {response.json()}")
        else:
            print(f"❌ Health check failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Health check error: {str(e)}")

def test_hackrx_run():
    """Test the main HackRx endpoint"""
    print("\nTesting HackRx run endpoint...")
    
    # Test data
    test_request = {
        "documents": "https://hackrx.blob.core.windows.net/assets/policy.pdf?sv=2023-01-03&st=2025-07-04T09%3A11%3A24Z&se=2027-07-05T09%3A11%3A00Z&sr=b&sp=r&sig=N4a9OU0w0QXO6AOIBiu4bpl7AXvEZogeT%2FjUHNO7HzQ%3D",
        "questions": [
            "What is the grace period for premium payment under the National Parivar Mediclaim Plus Policy?",
            "What is the waiting period for pre-existing diseases (PED) to be covered?"
        ]
    }
    
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    
    try:
        start_time = time.time()
        response = requests.post(
            f"{BASE_URL}/hackrx/run",
            json=test_request,
            headers=headers,
            timeout=60
        )
        end_time = time.time()
        
        print(f"Response time: {end_time - start_time:.2f}s")
        
        if response.status_code == 200:
            print("✅ HackRx run test passed")
            result = response.json()
            print(f"Number of answers: {len(result.get('answers', []))}")
            for i, answer in enumerate(result.get('answers', []), 1):
                print(f"Answer {i}: {answer[:100]}...")
        else:
            print(f"❌ HackRx run test failed: {response.status_code}")
            print(f"Error: {response.text}")
            
    except Exception as e:
        print(f"❌ HackRx run test error: {str(e)}")

def main():
    """Main test function"""
    print("🚀 Starting HackRx 6.0 API tests...")
    print(f"Base URL: {BASE_URL}")
    
    # Test health check
    test_health_check()
    
    # Test main endpoint
    test_hackrx_run()
    
    print("\n✨ Tests completed!")

if __name__ == "__main__":
    main() 