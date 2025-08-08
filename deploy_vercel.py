#!/usr/bin/env python3
"""
Vercel Deployment Script for HackRx 6.0
"""

import os
import subprocess
import sys

def check_vercel_cli():
    """Check if Vercel CLI is installed"""
    try:
        result = subprocess.run(['vercel', '--version'], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ Vercel CLI found: {result.stdout.strip()}")
            return True
        else:
            print("❌ Vercel CLI not found")
            return False
    except FileNotFoundError:
        print("❌ Vercel CLI not installed")
        return False

def check_files():
    """Check if required files exist"""
    required_files = [
        'app/main.py',
        'requirements.txt',
        'vercel.json',
        'runtime.txt'
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print(f"❌ Missing required files: {', '.join(missing_files)}")
        return False
    
    print("✅ All required files found")
    return True

def deploy_to_vercel():
    """Deploy to Vercel"""
    print("\n🚀 Deploying to Vercel...")
    
    try:
        # Run vercel --prod
        result = subprocess.run(['vercel', '--prod'], capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Deployment successful!")
            print(result.stdout)
            return True
        else:
            print("❌ Deployment failed!")
            print(result.stderr)
            return False
            
    except Exception as e:
        print(f"❌ Deployment error: {str(e)}")
        return False

def main():
    """Main deployment function"""
    print("🎯 HackRx 6.0 - Vercel Deployment")
    print("=" * 40)
    
    # Check prerequisites
    if not check_vercel_cli():
        print("\n📦 Installing Vercel CLI...")
        try:
            subprocess.run(['npm', 'install', '-g', 'vercel'], check=True)
            print("✅ Vercel CLI installed successfully")
        except subprocess.CalledProcessError:
            print("❌ Failed to install Vercel CLI")
            print("Please install manually: npm install -g vercel")
            return
    
    if not check_files():
        print("❌ Please ensure all required files exist before deploying")
        return
    
    # Deploy
    if deploy_to_vercel():
        print("\n🎉 Deployment completed successfully!")
        print("\n📋 Next steps:")
        print("1. Configure environment variables in Vercel dashboard")
        print("2. Test your deployed application")
        print("3. Update your API keys in Vercel environment variables")
    else:
        print("\n❌ Deployment failed. Please check the error messages above.")

if __name__ == "__main__":
    main() 