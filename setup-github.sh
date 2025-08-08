#!/bin/bash

# GitHub Repository Setup Script for Cursor Chat Recovery Tools
# This script helps you initialize and push the project to GitHub

set -e

echo "🚀 Setting up GitHub repository for Cursor Chat Recovery Tools"
echo ""

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed. Please install Git first."
    exit 1
fi

# Check if we're in the right directory
if [ ! -f "export_chats.py" ] || [ ! -f "clean_history.js" ]; then
    echo "❌ Please run this script from the cursor-chat-recovery directory"
    exit 1
fi

# Initialize git repository
if [ ! -d ".git" ]; then
    echo "📁 Initializing Git repository..."
    git init
else
    echo "📁 Git repository already exists"
fi

# Add all files
echo "📝 Adding files to Git..."
git add .

# Create initial commit
echo "💾 Creating initial commit..."
git commit -m "Initial commit: Cursor Chat Recovery Tools v1.0.0

- Add Python script for exporting chat data from Cursor workspaces
- Add Node.js script for cleaning and processing chat data
- Add comprehensive documentation and guides
- Add cross-platform support (macOS, Windows, Linux)
- Add testing and validation tools
- Add GitHub Actions workflow for CI/CD
- Add issue templates and contribution guidelines"

echo ""
echo "✅ Local Git repository is ready!"
echo ""

# Ask user if they want to create GitHub repository
read -p "Do you want to create a GitHub repository? (y/n): " -n 1 -r
echo ""

if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "🌐 Creating GitHub repository..."
    echo ""
    
    # Get repository name
    read -p "Enter GitHub username: " github_username
    read -p "Enter repository name (default: cursor-chat-recovery): " repo_name
    repo_name=${repo_name:-cursor-chat-recovery}
    
    echo ""
    echo "📋 Repository details:"
    echo "  Username: $github_username"
    echo "  Repository: $repo_name"
    echo "  URL: https://github.com/$github_username/$repo_name"
    echo ""
    
    read -p "Is this correct? (y/n): " -n 1 -r
    echo ""
    
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        # Create GitHub repository using GitHub CLI if available
        if command -v gh &> /dev/null; then
            echo "🔧 Using GitHub CLI to create repository..."
            gh repo create "$github_username/$repo_name" \
                --public \
                --description "A comprehensive toolkit for recovering lost chat history from Cursor's workspace storage" \
                --homepage "https://github.com/$github_username/$repo_name#readme" \
                --source . \
                --remote origin \
                --push
        else
            echo "📝 Manual GitHub repository creation required:"
            echo ""
            echo "1. Go to https://github.com/new"
            echo "2. Repository name: $repo_name"
            echo "3. Description: A comprehensive toolkit for recovering lost chat history from Cursor's workspace storage"
            echo "4. Make it Public"
            echo "5. Don't initialize with README (we already have one)"
            echo "6. Click 'Create repository'"
            echo ""
            echo "Then run these commands:"
            echo "  git remote add origin https://github.com/$github_username/$repo_name.git"
            echo "  git branch -M main"
            echo "  git push -u origin main"
            echo ""
            
            read -p "Press Enter when you've created the repository..."
            
            # Add remote and push
            echo "🔗 Adding remote origin..."
            git remote add origin "https://github.com/$github_username/$repo_name.git"
            
            echo "🌿 Setting main branch..."
            git branch -M main
            
            echo "📤 Pushing to GitHub..."
            git push -u origin main
        fi
        
        echo ""
        echo "🎉 Repository created successfully!"
        echo "🌐 View your repository at: https://github.com/$github_username/$repo_name"
        echo ""
        echo "📋 Next steps:"
        echo "1. Update the repository URL in package.json"
        echo "2. Update the repository URL in README.md"
        echo "3. Update the repository URL in CHANGELOG.md"
        echo "4. Add topics and description on GitHub"
        echo "5. Enable GitHub Actions in the repository settings"
        echo ""
    else
        echo "❌ Repository creation cancelled"
    fi
else
    echo "📝 Skipping GitHub repository creation"
    echo ""
    echo "To create the repository manually:"
    echo "1. Go to https://github.com/new"
    echo "2. Create a new repository"
    echo "3. Follow the instructions above"
fi

echo ""
echo "✅ Setup complete!"
echo ""
echo "📚 Documentation files created:"
echo "  - README.md (main documentation)"
echo "  - README_recovery.md (detailed usage)"
echo "  - RECOVERY_GUIDE.md (comprehensive guide)"
echo "  - CONTRIBUTING.md (contribution guidelines)"
echo "  - CHANGELOG.md (version history)"
echo "  - LICENSE (MIT license)"
echo ""
echo "🔧 GitHub files created:"
echo "  - .gitignore (file exclusions)"
echo "  - .github/ISSUE_TEMPLATE/ (issue templates)"
echo "  - .github/PULL_REQUEST_TEMPLATE.md (PR template)"
echo "  - .github/workflows/test.yml (CI/CD workflow)"
echo ""
echo "🚀 Your Cursor Chat Recovery Tools are ready for GitHub!"
