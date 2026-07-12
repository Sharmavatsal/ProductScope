# 🚀 Push Project to GitHub

## Choose Your Project Name First!

See `PROJECT_NAMES_SUGGESTIONS.md` for suggestions.  
**Recommended:** `ProductIQ` or `SmartCatalog`

For this guide, I'll use **`productiq`** - replace with your chosen name.

---

## 📋 Prerequisites

1. ✅ GitHub account created (https://github.com/signup)
2. ✅ Git installed on your computer
3. ✅ Git configured with your credentials

### Check if Git is installed:
```bash
git --version
```

### Configure Git (if first time):
```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

---

## 🎯 Method 1: Complete Setup (Recommended)

### Step 1: Create .gitignore File
```bash
# Navigate to project root
cd "E:\Project\LaunchED_Global - MANUAL"

# Create .gitignore (Windows PowerShell)
@"
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
.venv/

# Jupyter Notebook
.ipynb_checkpoints/
*.ipynb_checkpoints

# Models (too large for GitHub)
backend/models/*.pkl
backend/models/*.npy
*.pkl
*.npy

# Data files (optional - comment out if you want to include)
# data/*.csv

# Environment variables
.env
.env.local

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

# Test files
test_*.py
"@ | Out-File -FilePath .gitignore -Encoding utf8
```

### Step 2: Initialize Git Repository
```bash
git init
```

### Step 3: Create README.md
```bash
# Create a README (or edit existing one)
@"
# ProductIQ - AI-Powered Product Intelligence Platform

🎯 Machine learning dashboard for e-commerce product classification, clustering, and entity matching.

## Features

- 🔍 **Product Classification** - Automatic category prediction with 98%+ accuracy
- 📊 **Product Clustering** - K-Means clustering with interactive visualization
- 🔗 **Entity Matching** - Semantic similarity matching across languages
- 📈 **Analytics Dashboard** - Real-time insights on 35K+ products

## Tech Stack

- **Backend:** Python, FastAPI, scikit-learn, sentence-transformers
- **Frontend:** Vanilla JavaScript, HTML5, CSS3
- **ML:** TF-IDF, Logistic Regression, K-Means, UMAP
- **Dataset:** 35,311 products, 10 categories, 306 merchants

## Quick Start

1. **Install dependencies:**
   \`\`\`bash
   pip install fastapi uvicorn scikit-learn sentence-transformers pandas numpy joblib
   \`\`\`

2. **Start backend:**
   \`\`\`bash
   cd backend
   uvicorn main:app --host 0.0.0.0 --port 8000
   \`\`\`

3. **Start frontend:**
   \`\`\`bash
   python run_frontend.py
   \`\`\`

4. **Open browser:**
   \`\`\`
   http://localhost:5173
   \`\`\`

## Documentation

- 📖 [How to Run](HOW_TO_RUN.md) - Complete setup guide
- 🚀 [Quick Start](QUICK_START.md) - Get started in 3 steps
- 📚 [Project Explanation](PROJECT_EXPLANATION.md) - Technical deep dive

## Performance

- Classification: <100ms per request
- Clustering: 1-2 seconds for 35K products
- Entity Matching: <200ms per comparison
- Model Loading: 5-10 seconds at startup

## Model Training

See \`notebooks/\` for training scripts:
1. \`01_train_classifier.ipynb\` - Train classification model
2. \`02_build_embeddings.ipynb\` - Generate embeddings
3. \`03_entity_matching.ipynb\` - Entity matching analysis

## Screenshots

![Dashboard](screenshots/dashboard.png)
![Classification](screenshots/classify.png)
![Clustering](screenshots/cluster.png)

## License

MIT License - see LICENSE file

## Author

**Your Name**  
- GitHub: [@yourusername](https://github.com/yourusername)
- LinkedIn: [Your Profile](https://linkedin.com/in/yourprofile)
- Email: your.email@example.com

## Acknowledgments

- Dataset: PriceRunner product catalog
- Models: scikit-learn, sentence-transformers
- Embeddings: all-MiniLM-L6-v2

---

⭐ Star this repo if you find it useful!
"@ | Out-File -FilePath README.md -Encoding utf8
```

### Step 4: Stage All Files
```bash
git add .
```

### Step 5: Create First Commit
```bash
git commit -m "Initial commit: ProductIQ - AI-Powered Product Intelligence Platform"
```

### Step 6: Create GitHub Repository

**Option A: Via GitHub Website (Easier)**
1. Go to https://github.com/new
2. Repository name: `productiq`
3. Description: "AI-Powered Product Intelligence Platform - ML-based classification, clustering & entity matching"
4. Choose Public or Private
5. **DO NOT** initialize with README (we already have one)
6. Click "Create repository"

**Option B: Via GitHub CLI (if installed)**
```bash
gh repo create productiq --public --source=. --description="AI-Powered Product Intelligence Platform"
```

### Step 7: Connect to GitHub and Push
```bash
# Add remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/productiq.git

# Rename branch to main (if needed)
git branch -M main

# Push to GitHub
git push -u origin main
```

---

## 🎯 Method 2: Quick Push (Already have Git setup)

```bash
cd "E:\Project\LaunchED_Global - MANUAL"

# Initialize and commit
git init
git add .
git commit -m "Initial commit: ProductIQ"

# Create repo on GitHub and push (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/productiq.git
git branch -M main
git push -u origin main
```

---

## 📦 What Gets Pushed to GitHub

### ✅ Included:
- ✅ Source code (`backend/main.py`, `frontend/index.html`)
- ✅ Notebooks (`notebooks/*.ipynb`)
- ✅ Documentation (`.md` files)
- ✅ Dataset (`data/dataset.csv`) - if not excluded
- ✅ Helper scripts (`run_frontend.py`)
- ✅ Configuration files

### ❌ Excluded (by .gitignore):
- ❌ Model files (`*.pkl`, `*.npy`) - too large (>100MB)
- ❌ Python cache (`__pycache__/`)
- ❌ Virtual environments (`venv/`)
- ❌ IDE files (`.vscode/`, `.idea/`)

---

## 🚨 Important: Model Files

**Problem:** Model files are too large for GitHub (>100MB limit)

**Solutions:**

### Option 1: Git LFS (Large File Storage)
```bash
# Install Git LFS
# Download from: https://git-lfs.github.com/

# Initialize LFS
git lfs install

# Track large files
git lfs track "backend/models/*.pkl"
git lfs track "backend/models/*.npy"

# Add .gitattributes
git add .gitattributes

# Commit and push
git add backend/models/
git commit -m "Add model files with Git LFS"
git push
```

### Option 2: Host Models Separately (Recommended)
```bash
# Upload models to:
# - Google Drive
# - Dropbox
# - AWS S3
# - GitHub Releases (up to 2GB)

# Add download instructions to README:
# "Download models from: [your-link]"
# "Extract to backend/models/"
```

### Option 3: Include Training Instructions
```markdown
Add to README.md:

## Model Training Required

Models are not included in this repository. Train them locally:

1. Install dependencies: `pip install -r requirements.txt`
2. Run `notebooks/01_train_classifier.ipynb`
3. Run `notebooks/02_build_embeddings.ipynb`
4. Models will be saved to `backend/models/`
```

---

## 📸 Add Screenshots (Optional but Recommended)

### Step 1: Create Screenshots Folder
```bash
mkdir screenshots
```

### Step 2: Take Screenshots
1. Open your application
2. Take screenshots of:
   - Main dashboard
   - Classification tab
   - Clustering visualization
   - Entity matching

### Step 3: Add to Git
```bash
git add screenshots/
git commit -m "Add screenshots"
git push
```

---

## 🔄 Future Updates

### Make Changes and Push
```bash
# After editing files
git add .
git commit -m "Description of changes"
git push
```

### Common Commit Messages
```bash
git commit -m "Add feature: real-time search"
git commit -m "Fix: CORS issue in frontend"
git commit -m "Update: improved classification accuracy"
git commit -m "Docs: add API documentation"
git commit -m "Refactor: optimize clustering algorithm"
```

---

## 📝 Create a Good Repository Description

### On GitHub Repository:
**Description:**
```
🎯 AI-Powered Product Intelligence Platform | Product classification, clustering & entity matching using ML | 98% accuracy on 35K+ products | FastAPI + scikit-learn + sentence-transformers
```

**Topics (Tags):**
```
machine-learning
product-classification
entity-matching
fastapi
scikit-learn
sentence-transformers
k-means-clustering
nlp
python
artificial-intelligence
e-commerce
dashboard
```

---

## 🎯 Complete Commands Summary

```bash
# 1. Navigate to project
cd "E:\Project\LaunchED_Global - MANUAL"

# 2. Create .gitignore
# (Use the content from Step 1 above)

# 3. Initialize Git
git init

# 4. Add all files
git add .

# 5. First commit
git commit -m "Initial commit: ProductIQ - AI-Powered Product Intelligence Platform"

# 6. Create repo on GitHub (do this on github.com)

# 7. Add remote (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/productiq.git

# 8. Rename branch to main
git branch -M main

# 9. Push to GitHub
git push -u origin main
```

---

## ❓ Troubleshooting

### Problem: "Repository not found"
**Solution:** Make sure repository exists on GitHub and username is correct

### Problem: "Authentication failed"
**Solution:** 
```bash
# Use Personal Access Token instead of password
# Generate token: GitHub → Settings → Developer settings → Personal access tokens

# Or use GitHub CLI
gh auth login
```

### Problem: "File too large"
**Solution:** 
```bash
# Remove large file from staging
git rm --cached backend/models/embeddings.npy

# Add to .gitignore
echo "backend/models/*.npy" >> .gitignore

# Commit
git add .gitignore
git commit -m "Exclude large model files"
```

### Problem: "Failed to push"
**Solution:**
```bash
# Pull first if remote has changes
git pull origin main --rebase

# Then push
git push origin main
```

---

## 🎨 Make Repository Look Professional

### Add These Files:

#### 1. LICENSE
```bash
# Visit: https://choosealicense.com/
# Choose MIT License (most common for open source)
# Add LICENSE file to root
```

#### 2. CONTRIBUTING.md
```markdown
# Contributing to ProductIQ

We welcome contributions! Please follow these guidelines:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Commit changes: `git commit -m "Add feature"`
4. Push to branch: `git push origin feature-name`
5. Submit Pull Request

## Code Style
- Follow PEP 8 for Python
- Use meaningful variable names
- Add comments for complex logic
- Write tests for new features
```

#### 3. requirements.txt
```bash
# Create requirements.txt
@"
fastapi>=0.104.0
uvicorn>=0.24.0
scikit-learn>=1.3.0
sentence-transformers>=2.2.0
pandas>=2.0.0
numpy>=1.24.0
joblib>=1.3.0
"@ | Out-File -FilePath requirements.txt -Encoding utf8
```

---

## 🌟 After Pushing

### 1. Add Repository to Your CV
```markdown
**ProductIQ** - AI-Powered Product Intelligence Platform  
GitHub: github.com/yourusername/productiq  
- Developed ML-based product classification system (98% accuracy)
- Implemented semantic entity matching across 35K+ products
- Built real-time clustering visualization dashboard
```

### 2. Share on LinkedIn
```
🚀 Just published my latest project: ProductIQ!

An AI-powered product intelligence platform featuring:
✅ Machine learning classification (98% accuracy)
✅ K-Means clustering with interactive visualization
✅ Semantic entity matching across languages
✅ Real-time analytics on 35K+ products

Built with Python, FastAPI, scikit-learn, and sentence-transformers.

Check it out: github.com/yourusername/productiq

#MachineLearning #AI #Python #DataScience #OpenSource
```

### 3. Pin Repository on GitHub
- Go to your GitHub profile
- Click "Customize your pins"
- Select this repository
- It will appear at the top of your profile

---

## ✅ Checklist

- [ ] Git installed and configured
- [ ] .gitignore created
- [ ] README.md created/updated
- [ ] Repository created on GitHub
- [ ] Code pushed successfully
- [ ] requirements.txt added
- [ ] Screenshots added (optional)
- [ ] LICENSE file added
- [ ] Repository description set
- [ ] Topics/tags added
- [ ] Pinned on profile (optional)
- [ ] Shared on LinkedIn (optional)

---

**🎉 Congratulations!** Your project is now on GitHub and ready to share with the world!

**Repository URL:** `https://github.com/YOUR_USERNAME/productiq`
