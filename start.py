#!/usr/bin/env python3
"""
Quick start script for HackRx 6.0
"""

import os
import sys
import subprocess
import time

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        sys.exit(1)
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")

def check_dependencies():
    """Check if required dependencies are installed"""
    try:
        import fastapi
        import uvicorn
        import openai
        import pinecone
        print("✅ All dependencies are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Please run: pip install -r requirements.txt")
        return False

def check_env_file():
    """Check if .env file exists"""
    if not os.path.exists('.env'):
        print("⚠️  .env file not found")
        print("Creating .env file from template...")
        if os.path.exists('env.example'):
            with open('env.example', 'r') as f:
                content = f.read()
            with open('.env', 'w') as f:
                f.write(content)
            print("✅ Created .env file")
            print("⚠️  Please update .env file with your API keys")
        else:
            print("❌ env.example not found")
            return False
    else:
        print("✅ .env file exists")
    return True

def check_api_keys():
    """Check if API keys are configured"""
    from dotenv import load_dotenv
    load_dotenv()
    
    missing_keys = []
    
    if not os.getenv('OPENAI_API_KEY'):
        missing_keys.append('OPENAI_API_KEY')
    if not os.getenv('PINECONE_API_KEY'):
        missing_keys.append('PINECONE_API_KEY')
    if not os.getenv('PINECONE_ENVIRONMENT'):
        missing_keys.append('PINECONE_ENVIRONMENT')
    if not os.getenv('API_KEY'):
        missing_keys.append('API_KEY')
    
    if missing_keys:
        print(f"⚠️  Missing API keys: {', '.join(missing_keys)}")
        print("Please update your .env file with the required API keys")
        return False
    else:
        print("✅ All API keys are configured")
        return True

def start_server():
    """Start the FastAPI server"""
    print("\n🚀 Starting HackRx 6.0 server...")
    print("Server will be available at: http://localhost:8000")
    print("Press Ctrl+C to stop the server")
    print("-" * 50)
    
    try:
        subprocess.run([
            sys.executable, "-m", "uvicorn", 
            "app.main:app", 
            "--reload", 
            "--host", "0.0.0.0", 
            "--port", "8000"
        ])
    except KeyboardInterrupt:
        print("\n👋 Server stopped")

def main():
    """Main function"""
    print("🎯 HackRx 6.0 - Quick Start")
    print("=" * 40)
    
    # Check Python version
    check_python_version()
    
    # Check dependencies
    if not check_dependencies():
        print("\n📦 Installing dependencies...")
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        if not check_dependencies():
            sys.exit(1)
    
    # Check environment file
    if not check_env_file():
        sys.exit(1)
    
    # Check API keys
    if not check_api_keys():
        print("\n🔑 Please configure your API keys in the .env file:")
        print("1. Get OpenAI API key from: https://platform.openai.com/api-keys")
        print("2. Get Pinecone API key from: https://app.pinecone.io/")
        print("3. Update the .env file with your keys")
        print("4. Run this script again")
        sys.exit(1)
    
    # Start server
    start_server()

if __name__ == "__main__":
    main() 