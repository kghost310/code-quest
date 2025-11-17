#!/bin/bash
# CODE QUEST: Adventure Through the Worlds - GitHub Push Script
# Run this to push everything to GitHub

set -e  # Exit on error

echo "🚀 CODE QUEST: Adventure Through the Worlds - GitHub Push Script"
echo "=============================================="
echo ""

# Check if git is initialized
if [ ! -d ".git" ]; then
    echo "📁 Initializing Git repository..."
    git init
    echo "✅ Git initialized"
else
    echo "✅ Git already initialized"
fi

# Configure git user
echo ""
echo "⚙️  Configuring Git user..."
git config user.email "github@emergent.sh"
git config user.name "emergent-agent-e1"
echo "✅ Git configured"

# Create .gitignore
echo ""
echo "📝 Creating .gitignore..."
cat > .gitignore << 'EOF'
# Dependencies
node_modules/
__pycache__/
*.pyc
*.pyo
*.pyd
.Python
env/
venv/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Logs
*.log
npm-debug.log*
yarn-debug.log*
yarn-error.log*

# Build
build/
dist/

# Environment variables (keep .env.example, ignore actual .env with secrets)
backend/.env
frontend/.env

# Database
*.db
*.sqlite

# Docker
.dockerignore
EOF
echo "✅ .gitignore created"

# Add all files
echo ""
echo "📦 Adding all files..."
git add .

# Check if there are changes to commit
if git diff --staged --quiet; then
    echo "⚠️  No changes to commit"
else
    echo "✅ Files added"
    
    # Commit
    echo ""
    echo "💾 Creating commit..."
    git commit -m "Initial commit: CODE QUEST - Kid-friendly Python learning game with 20 missions across 4 themed worlds"
    echo "✅ Commit created"
fi

# Check if remote exists
if git remote | grep -q "origin"; then
    echo "✅ Remote 'origin' already exists"
else
    echo ""
    echo "🔗 Adding GitHub remote..."
    read -p "Enter your GitHub username [kghost310]: " username
    username=${username:-kghost310}
    
    read -p "Enter repository name [code-quest]: " repo
    repo=${repo:-code-quest}
    
    git remote add origin https://github.com/$username/$repo.git
    echo "✅ Remote added: https://github.com/$username/$repo.git"
fi

# Set main branch
echo ""
echo "🌿 Setting main branch..."
git branch -M main

# Push to GitHub
echo ""
echo "🚀 Pushing to GitHub..."
echo "⚠️  You will be asked for credentials:"
echo "   Username: kghost310"
echo "   Password: Use your GitHub Personal Access Token (NOT your password!)"
echo ""
echo "Don't have a token? Create one at: https://github.com/settings/tokens"
echo "   - Click 'Generate new token (classic)'"
echo "   - Name it: 'UNRAID Deploy'"
echo "   - Check: repo"
echo "   - Click: Generate token"
echo "   - COPY THE TOKEN and use it as password"
echo ""
read -p "Press Enter to continue with push..."

git push -u origin main

echo ""
echo "🎉 SUCCESS! Your code is now on GitHub!"
echo ""
echo "📍 Repository URL: https://github.com/kghost310/code-quest"
echo ""
echo "Next steps for UNRAID:"
echo "1. Go to the URL above to verify your files"
echo "2. SSH into your UNRAID server"
echo "3. Clone the repository:"
echo "   cd /mnt/user/appdata"
echo "   git clone https://github.com/kghost310/code-quest.git"
echo "4. Create .env files with your keys:"
echo "   cd code-quest"
echo "   # Copy and edit .env files"
echo "   cp backend/.env.example backend/.env"
echo "   cp frontend/.env.example frontend/.env"
echo "5. Start with Docker Compose:"
echo "   docker-compose up -d"
echo "6. Access your app:"
echo "   http://YOUR_UNRAID_IP:3031"
echo ""
echo "🔥 LET'S GO! 🚀"
