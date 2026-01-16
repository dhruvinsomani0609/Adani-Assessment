# GitHub Upload Guide

Complete step-by-step instructions to upload your PDF Q&A System to GitHub.

## 📋 Prerequisites

- Git installed on your computer
- GitHub account (create one at [github.com](https://github.com))

## 🚀 Method 1: Using Git Command Line (Recommended)

### Step 1: Install Git (if not already installed)

Download and install Git from: [https://git-scm.com/downloads](https://git-scm.com/downloads)

Verify installation:
```bash
git --version
```

### Step 2: Configure Git (First Time Only)

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

### Step 3: Create a GitHub Repository

1. Go to [github.com](https://github.com)
2. Click the **"+"** icon in the top right
3. Select **"New repository"**
4. Fill in:
   - **Repository name**: `pdf-qa-system` (or your preferred name)
   - **Description**: "PDF Q&A System with Grounded Citations using Google Gemini"
   - **Visibility**: Choose Public or Private
   - **DO NOT** initialize with README (we already have one)
5. Click **"Create repository"**

### Step 4: Initialize Git in Your Project

Open terminal/PowerShell in your project directory:

```bash
cd "c:\Users\Dhruvin Somani\Downloads\Adani Assesment"
```

Initialize Git:
```bash
git init
```

### Step 5: Add Files to Git

```bash
# Add all files
git add .

# Check what will be committed
git status
```

### Step 6: Create First Commit

```bash
git commit -m "Initial commit: PDF Q&A System with Gemini API"
```

### Step 7: Connect to GitHub

Replace `YOUR_USERNAME` and `REPO_NAME` with your actual values:

```bash
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git
```

Example:
```bash
git remote add origin https://github.com/dhruvin/pdf-qa-system.git
```

### Step 8: Push to GitHub

```bash
# For first push
git branch -M main
git push -u origin main
```

**Done!** 🎉 Your code is now on GitHub!

---

## 🖱️ Method 2: Using GitHub Desktop (Easier for Beginners)

### Step 1: Install GitHub Desktop

Download from: [https://desktop.github.com/](https://desktop.github.com/)

### Step 2: Sign In

1. Open GitHub Desktop
2. Sign in with your GitHub account

### Step 3: Add Your Project

1. Click **"File"** → **"Add local repository"**
2. Browse to: `c:\Users\Dhruvin Somani\Downloads\Adani Assesment`
3. Click **"Add repository"**

If it says "This directory does not appear to be a Git repository":
1. Click **"create a repository"**
2. Keep the default settings
3. Click **"Create repository"**

### Step 4: Commit Changes

1. You'll see all your files in the left panel
2. Write a commit message: "Initial commit: PDF Q&A System"
3. Click **"Commit to main"**

### Step 5: Publish to GitHub

1. Click **"Publish repository"** button
2. Choose:
   - **Name**: `pdf-qa-system`
   - **Description**: "PDF Q&A System with Grounded Citations"
   - **Keep code private**: Check if you want it private
3. Click **"Publish repository"**

**Done!** 🎉

---

## 🌐 Method 3: Upload via GitHub Web Interface (Quick & Simple)

### Step 1: Create New Repository

1. Go to [github.com/new](https://github.com/new)
2. Create repository (same as Method 1, Step 3)

### Step 2: Upload Files

1. On the repository page, click **"uploading an existing file"**
2. Drag and drop ALL your project files
3. Or click **"choose your files"** and select all files
4. Write commit message: "Initial commit"
5. Click **"Commit changes"**

**Note**: This method doesn't preserve Git history but is fastest.

---

## ⚠️ Important: Protect Your API Key!

### Before Uploading, Verify .gitignore

Your `.gitignore` file should already contain:

```
.env
*.pdf
!sample.pdf
```

This ensures:
- ✅ `.env` file (with API key) is NOT uploaded
- ✅ PDF files are NOT uploaded (except sample.pdf if you want)
- ✅ Only code and documentation are uploaded

### Double-Check

```bash
# See what will be uploaded
git status

# Make sure .env is NOT listed
```

If `.env` appears, it means it will be uploaded! **STOP** and add it to `.gitignore`.

---

## 📝 After Upload: Update README

Add a badge and update the repository URL in your README:

```markdown
# PDF Q&A System

[![GitHub](https://img.shields.io/badge/GitHub-Repository-blue)](https://github.com/YOUR_USERNAME/pdf-qa-system)

...rest of README...
```

---

## 🔄 Making Updates Later

When you make changes to your code:

```bash
# Add changed files
git add .

# Commit with a message
git commit -m "Description of changes"

# Push to GitHub
git push
```

Or use GitHub Desktop:
1. Make changes
2. Commit with message
3. Click "Push origin"

---

## 📚 Useful Git Commands

```bash
# Check status
git status

# See commit history
git log

# Create a new branch
git checkout -b feature-name

# Switch branches
git checkout main

# Pull latest changes
git pull

# Clone repository to another computer
git clone https://github.com/YOUR_USERNAME/REPO_NAME.git
```

---

## 🎯 Quick Reference

### First Time Setup
```bash
cd "c:\Users\Dhruvin Somani\Downloads\Adani Assesment"
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git
git branch -M main
git push -u origin main
```

### Regular Updates
```bash
git add .
git commit -m "Your message"
git push
```

---

## ✅ Verification

After uploading, verify:

1. ✅ All code files are visible on GitHub
2. ✅ README.md displays correctly
3. ✅ `.env` file is **NOT** visible (should be ignored)
4. ✅ Repository description is set
5. ✅ License is added (optional)

---

## 🆘 Troubleshooting

### "Permission denied"
- Make sure you're logged into GitHub
- Use personal access token instead of password
- Generate token at: Settings → Developer settings → Personal access tokens

### "Repository not found"
- Check the repository URL is correct
- Make sure repository exists on GitHub
- Verify you have access to the repository

### "Failed to push"
- Pull latest changes first: `git pull`
- Then push: `git push`

### Large files error
- GitHub has 100MB file limit
- Remove large PDFs or use Git LFS

---

## 🎓 Resources

- [Git Documentation](https://git-scm.com/doc)
- [GitHub Guides](https://guides.github.com/)
- [GitHub Desktop Help](https://docs.github.com/en/desktop)

---

## 📧 Need Help?

If you encounter issues:
1. Check GitHub's [troubleshooting guide](https://docs.github.com/en/get-started)
2. Search on [Stack Overflow](https://stackoverflow.com/questions/tagged/git)
3. Ask in GitHub Community Forum

---

**Good luck with your upload!** 🚀
