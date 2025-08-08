# Vercel Deployment Guide - HackRx 6.0

## 🚀 Quick Deployment Steps

### 1. Login to Vercel
```bash
vercel login
```
- Choose your preferred login method (GitHub, Google, Email)
- Follow the browser prompts to complete authentication

### 2. Deploy to Vercel
```bash
vercel --prod
```

### 3. Configure Environment Variables

After deployment, you need to set up your environment variables in Vercel:

#### Option A: Using Vercel Dashboard
1. Go to [Vercel Dashboard](https://vercel.com/dashboard)
2. Select your project
3. Go to **Settings** → **Environment Variables**
4. Add the following variables:

```
OPENAI_API_KEY=your_openai_api_key_here
PINECONE_API_KEY=your_pinecone_api_key_here
PINECONE_ENVIRONMENT=your_pinecone_environment_here
API_KEY=your_custom_api_key_here
```

#### Option B: Using Vercel CLI
```bash
vercel env add OPENAI_API_KEY
vercel env add PINECONE_API_KEY
vercel env add PINECONE_ENVIRONMENT
vercel env add API_KEY
```

### 4. Redeploy with Environment Variables
```bash
vercel --prod
```

## 📁 Project Structure for Vercel

```
hackrx-6.0/
├── app/
│   ├── main.py              # FastAPI application
│   ├── config.py            # Configuration
│   ├── models/              # Pydantic models
│   ├── services/            # Business logic
│   └── utils/               # Utilities
├── requirements.txt         # Python dependencies
├── vercel.json             # Vercel configuration
├── runtime.txt             # Python version
└── .env                    # Local environment (not deployed)
```

## 🔧 Vercel Configuration

### vercel.json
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
  ],
  "env": {
    "PYTHONPATH": "."
  }
}
```

### runtime.txt
```
python-3.12
```

## 🌐 Accessing Your Deployed Application

After successful deployment, you'll get:
- **Production URL**: `https://your-project-name.vercel.app`
- **Preview URLs**: For each deployment

## 🧪 Testing Your Deployed Application

### Health Check
```bash
curl https://your-project-name.vercel.app/health
```

### Main API Endpoint
```bash
curl -X POST "https://your-project-name.vercel.app/hackrx/run" \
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

## 🔍 Troubleshooting

### Common Issues

1. **Environment Variables Not Set**
   - Ensure all required environment variables are configured in Vercel dashboard
   - Redeploy after adding environment variables

2. **Python Version Issues**
   - Ensure `runtime.txt` specifies `python-3.12`
   - Check Vercel logs for Python version conflicts

3. **Import Errors**
   - Ensure `PYTHONPATH` is set to "." in vercel.json
   - Check that all dependencies are in requirements.txt

4. **API Key Issues**
   - Verify API keys are correctly set in Vercel environment variables
   - Check that API keys are valid and have sufficient credits

### Checking Logs
```bash
vercel logs
```

## 🎯 Next Steps

1. **Test Your Deployment**: Use the provided test scripts with your production URL
2. **Monitor Performance**: Check Vercel dashboard for performance metrics
3. **Set Up Custom Domain**: Configure custom domain in Vercel dashboard
4. **Enable Analytics**: Set up Vercel Analytics for monitoring

## 📞 Support

If you encounter issues:
1. Check Vercel deployment logs
2. Verify environment variables are set correctly
3. Test locally first to ensure code works
4. Check Vercel documentation: https://vercel.com/docs 