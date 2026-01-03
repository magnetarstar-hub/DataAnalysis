# GitHub Repository Setup Guide

This document provides step-by-step instructions to create and push your data analysis project to GitHub.

## Prerequisites

- Git installed on your computer ([Download Git](https://git-scm.com/downloads))
- GitHub account ([Create Account](https://github.com/signup))
- Python 3.8+ installed

## Step 1: Create a New Repository on GitHub

1. Log in to your GitHub account
2. Click the **+** icon in the top right corner
3. Select **New repository**
4. Fill in the repository details:
   - **Repository name**: `data-analysis-project` (or your preferred name)
   - **Description**: "A comprehensive Python project for exploratory data analysis, missing value handling, relationship analysis, and linear regression with PCA"
   - **Public/Private**: Choose public to share your work
   - **Initialize repository**: 
     - ✅ Add a README file (optional - you already have one)
     - ✅ Add .gitignore (Python)
     - ✅ Add a license (MIT License recommended)
5. Click **Create repository**

## Step 2: Local Repository Setup

### Option A: If You Don't Have a Local Repository Yet

```bash
# Create project directory
mkdir data-analysis-project
cd data-analysis-project

# Initialize git
git init

# Create all the project files (as provided)
# Add the files from the artifacts to your project directory

# Add all files
git add .

# Initial commit
git commit -m "Initial commit: Add data analysis project structure"

# Add remote repository
git remote add origin https://github.com/yourusername/data-analysis-project.git

# Push to GitHub
git branch -M main
git push -u origin main
```

### Option B: If You Already Have Local Files

```bash
cd path/to/your/project

# Initialize git
git init

# Add all files
git add .

# Initial commit
git commit -m "Initial commit: Add data analysis project structure"

# Add remote repository
git remote add origin https://github.com/yourusername/data-analysis-project.git

# Push to GitHub
git branch -M main
git push -u origin main
```

## Step 3: Project Directory Structure Setup

Create the following directories in your project:

```bash
mkdir data
mkdir data/raw
mkdir data/processed
mkdir src
mkdir notebooks
mkdir results
mkdir results/figures
mkdir results/reports
```

## Step 4: Add Your Dataset

Place your dataset in the `data/raw/` directory:

```bash
# Example: Copy Iris dataset (for testing)
# You can download it from: https://www.kaggle.com/uciml/iris

# Or create sample data with Python:
python -c "
from sklearn import datasets
import pandas as pd

iris = datasets.load_iris()
df = pd.DataFrame(iris.data, columns=iris.feature_names)
df['Species'] = iris.target
df.to_csv('data/raw/iris.csv', index=False)
"
```

## Step 5: Set Up Virtual Environment and Dependencies

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Test the installation
python main.py
```

## Step 6: Push to GitHub

```bash
# Check status
git status

# Add changes
git add .

# Commit
git commit -m "Add virtual environment and data setup"

# Push
git push origin main
```

## Step 7: Subsequent Updates

After making changes to your project:

```bash
# Check what changed
git status

# Add specific files or all
git add .              # Add all changes
# or
git add filename.py    # Add specific file

# Commit with descriptive message
git commit -m "Description of changes"

# Push to GitHub
git push origin main
```

## Useful Git Commands

```bash
# View commit history
git log

# View differences
git diff

# Create a new branch for features
git checkout -b feature/new-feature
git push origin feature/new-feature

# View all branches
git branch -a

# Delete a branch
git branch -d branch-name
```

## Recommended GitHub Workflow

1. **Clone and Work**: `git clone` → make changes → test locally
2. **Commit Early and Often**: Small, focused commits with clear messages
3. **Push Regularly**: `git push` to keep remote in sync
4. **Use Branches**: Create branches for new features/experiments
5. **Pull Requests**: For collaboration, use PRs to review changes

## .gitignore File

The `.gitignore` file is already configured to exclude:
- Python cache files (`__pycache__/`, `*.pyc`)
- Virtual environment (`venv/`)
- IDE files (`.vscode/`, `.idea/`)
- Large generated files (`results/figures/`, `results/reports/`)
- OS files (`.DS_Store`, `Thumbs.db`)

## Collaborate with Others

To add collaborators:

1. Go to your repository on GitHub
2. Click **Settings**
3. Go to **Collaborators** (or **Manage access**)
4. Click **Add people**
5. Enter their GitHub username

They can then:
```bash
git clone https://github.com/yourusername/data-analysis-project.git
cd data-analysis-project
git checkout -b feature/their-feature
# Make changes
git commit -m "Description"
git push origin feature/their-feature
# Create Pull Request on GitHub
```

## Troubleshooting

### Issue: "fatal: not a git repository"
**Solution**: You haven't initialized git. Run `git init` in your project directory.

### Issue: "fatal: could not read Username"
**Solution**: Set up Git credentials:
```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

### Issue: "fatal: The current branch main does not have any commits yet"
**Solution**: Make sure you've committed changes: `git add .` then `git commit -m "Initial commit"`

### Issue: "Permission denied (publickey)"
**Solution**: Set up SSH keys. Follow [GitHub's SSH guide](https://docs.github.com/en/authentication/connecting-to-github-with-ssh)

## Additional Resources

- [GitHub Getting Started](https://docs.github.com/en/get-started)
- [Git Documentation](https://git-scm.com/doc)
- [Pro Git Book](https://git-scm.com/book/en/v2)
- [GitHub Flow Guide](https://guides.github.com/introduction/flow/)

## Next Steps

1. ✅ Create repository on GitHub
2. ✅ Set up local repository
3. ✅ Create project structure
4. ✅ Add your data
5. ✅ Create virtual environment
6. ✅ Push to GitHub
7. 📝 Write detailed analysis in notebooks/
8. 🚀 Share your project with others!

---

**Happy coding! 🎉**