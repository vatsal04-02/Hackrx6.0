# Deployment Guide - HackRx 6.0

## Prerequisites

1. **OpenAI API Key**: Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)
2. **Pinecone API Key**: Get your API key from [Pinecone Console](https://app.pinecone.io/)
3. **Pinecone Environment**: Note your Pinecone environment (e.g., `us-east1-gcp`)

## Environment Setup

1. **Copy environment file**:
   ```bash
   cp env.example .env
   ```

2. **Fill in your API keys** in `.env`:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   PINECONE_API_KEY=your_pinecone_api_key_here
   PINECONE_ENVIRONMENT=your_pinecone_environment_here
   API_KEY=your_custom_api_key_here
   ```

## Local Development

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application**:
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

3. **Test the API**:
   ```bash
   python test_api.py
   ```

## Deployment Options

### Option 1: Railway (Recommended)

1. **Install Railway CLI**:
   ```bash
   npm install -g @railway/cli
   ```

2. **Login to Railway**:
   ```bash
   railway login
   ```

3. **Initialize project**:
   ```bash
   railway init
   ```

4. **Set environment variables**:
   ```bash
   railway variables set OPENAI_API_KEY=your_openai_api_key
   railway variables set PINECONE_API_KEY=your_pinecone_api_key
   railway variables set PINECONE_ENVIRONMENT=your_pinecone_environment
   railway variables set API_KEY=your_custom_api_key
   ```

5. **Deploy**:
   ```bash
   railway up
   ```

### Option 2: Vercel

1. **Install Vercel CLI**:
   ```bash
   npm install -g vercel
   ```

2. **Create `vercel.json`**:
   ```json
   {
     "version": 2,
     "builds": [
       {
         "src": "app/main.py",
         "use": "@vercel/python"
       }
     ],
     "routes": [
       {
         "src": "/(.*)",
         "dest": "app/main.py"
       }
     ]
   }
   ```

3. **Deploy**:
   ```bash
   vercel --prod
   ```

### Option 3: Heroku

1. **Install Heroku CLI**:
   ```bash
   # Download from https://devcenter.heroku.com/articles/heroku-cli
   ```

2. **Create Heroku app**:
   ```bash
   heroku create your-app-name
   ```

3. **Set environment variables**:
   ```bash
   heroku config:set OPENAI_API_KEY=your_openai_api_key
   heroku config:set PINECONE_API_KEY=your_pinecone_api_key
   heroku config:set PINECONE_ENVIRONMENT=your_pinecone_environment
   heroku config:set API_KEY=your_custom_api_key
   ```

4. **Deploy**:
   ```bash
   git push heroku main
   ```

### Option 4: Docker

1. **Build Docker image**:
   ```bash
   docker build -t hackrx-app .
   ```

2. **Run container**:
   ```bash
   docker run -p 8000:8000 --env-file .env hackrx-app
   ```

## API Testing

### Using curl

```bash
# Health check
curl -X GET "https://your-app-url.railway.app/health"

# Test HackRx endpoint
curl -X POST "https://your-app-url.railway.app/hackrx/run" \
  -H "Authorization: Bearer your_api_key" \
  -H "Content-Type: application/json" \
  -d '{
    "documents": "https://hackrx.blob.core.windows.net/assets/policy.pdf?sv=2023-01-03&st=2025-07-04T09%3A11%3A24Z&se=2027-07-05T09%3A11%3A00Z&sr=b&sp=r&sig=N4a9OU0w0QXO6AOIBiu4bpl7AXvEZogeT%2FjUHNO7HzQ%3D",
    "questions": [
      "What is the grace period for premium payment under the National Parivar Mediclaim Plus Policy?",
      "What is the waiting period for pre-existing diseases (PED) to be covered?"
    ]
  }'
```

### Using Python

```python
import requests

url = "https://your-app-url.railway.app/hackrx/run"
headers = {
    "Authorization": "Bearer your_api_key",
    "Content-Type": "application/json"
}
data = {
    "documents": "https://hackrx.blob.core.windows.net/assets/policy.pdf?sv=2023-01-03&st=2025-07-04T09%3A11%3A24Z&se=2027-07-05T09%3A11%3A00Z&sr=b&sp=r&sig=N4a9OU0w0QXO6AOIBiu4bpl7AXvEZogeT%2FjUHNO7HzQ%3D",
    "questions": [
        "What is the grace period for premium payment under the National Parivar Mediclaim Plus Policy?",
        "What is the waiting period for pre-existing diseases (PED) to be covered?"
    ]
}

response = requests.post(url, json=data, headers=headers)
print(response.json())
```

## Monitoring and Logs

### Railway
```bash
railway logs
```

### Heroku
```bash
heroku logs --tail
```

### Vercel
```bash
vercel logs
```

## Troubleshooting

### Common Issues

1. **OpenAI API Key Error**:
   - Ensure your OpenAI API key is valid and has sufficient credits
   - Check if the key is properly set in environment variables

2. **Pinecone Connection Error**:
   - Verify your Pinecone API key and environment
   - Ensure the index name is correct

3. **Document Processing Error**:
   - Check if the document URL is accessible
   - Ensure the document format is supported (PDF, TXT)

4. **Timeout Issues**:
   - Increase timeout settings for large documents
   - Consider chunking documents into smaller pieces

### Performance Optimization

1. **Vector Database**:
   - Use appropriate index dimensions (1536 for OpenAI ada-002)
   - Optimize chunk size and overlap

2. **Caching**:
   - Implement Redis caching for frequently accessed documents
   - Cache embeddings to avoid reprocessing

3. **Concurrency**:
   - Use async/await for I/O operations
   - Implement connection pooling for databases

## Security Considerations

1. **API Key Management**:
   - Never commit API keys to version control
   - Use environment variables for sensitive data
   - Rotate keys regularly

2. **Input Validation**:
   - Validate all input parameters
   - Sanitize user inputs
   - Implement rate limiting

3. **HTTPS**:
   - Always use HTTPS in production
   - Configure SSL certificates properly

## Support

For issues and questions:
1. Check the logs for error messages
2. Verify environment variables are set correctly
3. Test with the provided test script
4. Contact the organizing team for assistance 