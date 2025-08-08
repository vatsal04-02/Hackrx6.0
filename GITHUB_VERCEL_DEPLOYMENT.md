# 🚀 GitHub → Vercel Deployment Guide

## Step 1: Configure Git (One-time setup)

### Configure your Git identity:
```bash
git config --global user.email "your-actual-email@example.com"
git config --global user.name "Your Actual Name"
```

**Replace with your actual email and name!**

## Step 2: Create GitHub Repository

### Option A: Using GitHub Web Interface (Recommended)

1. **Go to GitHub**: https://github.com
2. **Click "New repository"** (green button)
3. **Repository name**: `hackrx-6.0` (or any name you prefer)
4. **Description**: `AI-powered Document Q&A System for Bajaj Finserv Health HackRx 6.0`
5. **Make it Public** (or Private if you prefer)
6. **Don't initialize** with README, .gitignore, or license (we already have files)
7. **Click "Create repository"**

### Option B: Using GitHub CLI (if installed)
```bash
gh repo create hackrx-6.0 --public --description "AI-powered Document Q&A System for Bajaj Finserv Health HackRx 6.0"
```

## Step 3: Push to GitHub

### After creating the repository, GitHub will show you commands. Use these:

```bash
# Add your GitHub repository as remote origin
git remote add origin https://github.com/YOUR_USERNAME/hackrx-6.0.git

# Push to GitHub
git branch -M main
git push -u origin main
```

**Replace `YOUR_USERNAME` with your actual GitHub username!**

## Step 4: Deploy to Vercel from GitHub

### Option A: Using Vercel Dashboard (Recommended)

1. **Go to Vercel**: https://vercel.com
2. **Sign in** with your GitHub account
3. **Click "New Project"**
4. **Import Git Repository**: Select your `hackrx-6.0` repository
5. **Configure Project**:
   - **Framework Preset**: Other
   - **Root Directory**: `./` (leave as default)
   - **Build Command**: Leave empty (Vercel will auto-detect)
   - **Output Directory**: Leave empty
6. **Environment Variables**: Add these:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   PINECONE_API_KEY=your_pinecone_api_key_here
   PINECONE_ENVIRONMENT=your_pinecone_environment_here
   API_KEY=your_custom_api_key_here
   ```
7. **Click "Deploy"**

### Option B: Using Vercel CLI

```bash
# Link to your GitHub repository
vercel --link

# Deploy to production
vercel --prod
```

## Step 5: Verify Deployment

### Check your deployed application:
- **Production URL**: `https://your-project-name.vercel.app`
- **Health Check**: `https://your-project-name.vercel.app/health`

### Test your API:
```bash
# Health check
curl https://your-project-name.vercel.app/health

# Main API endpoint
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

## Step 6: Update Environment Variables

### In Vercel Dashboard:
1. Go to your project
2. **Settings** → **Environment Variables**
3. Add/Update these variables:
   ```
   OPENAI_API_KEY=your_actual_openai_key
   PINECONE_API_KEY=your_actual_pinecone_key
   PINECONE_ENVIRONMENT=your_actual_pinecone_environment
   API_KEY=your_actual_api_key
   ```
4. **Redeploy** the project

## 🔄 Continuous Deployment

### Future Updates:
1. **Make changes** to your code
2. **Commit and push** to GitHub:
   ```bash
   git add .
   git commit -m "Update: your changes description"
   git push
   ```
3. **Vercel automatically deploys** from GitHub!

## 📁 Project Structure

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
├── .gitignore              # Git ignore rules
├── README.md               # Project documentation
└── .env                    # Local environment (not in Git)
```

## 🎯 Benefits of GitHub → Vercel

1. **Version Control**: Track all changes
2. **Collaboration**: Work with team members
3. **Automatic Deployment**: Push to GitHub = Deploy to Vercel
4. **Rollback**: Easy to revert to previous versions
5. **Environment Variables**: Secure storage in Vercel
6. **Custom Domains**: Easy to set up custom domains

## 🔍 Troubleshooting

### Common Issues:

1. **Git Configuration**:
   - Ensure you've set your email and name
   - Use your actual GitHub email

2. **Repository Issues**:
   - Make sure repository is public (or Vercel has access)
   - Check repository name matches exactly

3. **Environment Variables**:
   - Ensure all required variables are set in Vercel
   - Redeploy after adding variables

4. **Build Issues**:
   - Check Vercel build logs
   - Ensure all dependencies are in requirements.txt

## 🎉 Success!

Once deployed, you'll have:
- ✅ **GitHub Repository**: Version controlled code
- ✅ **Vercel Deployment**: Live application
- ✅ **Automatic Updates**: Push to GitHub = Deploy to Vercel
- ✅ **Environment Variables**: Secure configuration
- ✅ **Custom Domain**: Easy to set up (optional)

Your HackRx 6.0 application is now **production-ready** and **continuously deployed**! 🚀 