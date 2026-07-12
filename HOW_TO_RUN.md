# How to Run LaunchedGlobal Project

## 📋 Quick Start Guide

Follow these simple steps to run the Product Intelligence Dashboard on your machine.

---

## ⚡ Method 1: Quick Start (Recommended)

### Step 1: Open Terminal
- Open PowerShell or Command Prompt
- Navigate to the project folder:
```bash
cd E:\Project\LaunchED_Global - MANUAL
```

### Step 2: Start the Backend Server
```bash
cd backend
uvicorn main:app --host 0.0.0.0 --port 8000
```

Wait for this message:
```
Models loaded successfully!
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

⏱️ **Loading Time:** 5-10 seconds (models need to load)

### Step 3: Open the Frontend
- Open a new tab in your web browser
- Drag and drop `frontend/index.html` into the browser
- **OR** right-click `frontend/index.html` → "Open with" → Chrome/Firefox/Edge

### Step 4: Start Using!
You should see the **Product Intelligence Dashboard** with three tabs:
- **Classify** - Predict product categories
- **Cluster** - Visualize product clusters
- **Entity Match** - Compare product similarity

---

## 🔧 Method 2: Detailed Setup (First Time)

### Prerequisites Check

#### 1. Check Python Installation
```bash
python --version
```
**Required:** Python 3.8 or higher

#### 2. Check if Dependencies are Installed
```bash
python -c "import fastapi, uvicorn, sklearn, sentence_transformers, pandas; print('All packages installed!')"
```

If you see an error, install dependencies:
```bash
pip install fastapi uvicorn scikit-learn sentence-transformers pandas numpy joblib
```

#### 3. Verify Model Files Exist
Navigate to `backend/models/` and check these files exist:
- ✅ `classifier.pkl`
- ✅ `data.pkl`
- ✅ `embeddings.npy`
- ✅ `label_encoder.pkl`
- ✅ `tfidf.pkl`
- ✅ `umap_2d.npy`

If missing, you need to run the training notebooks first (see "Training Models" section).

---

## 🚀 Running the Project

### Terminal 1: Start Backend Server

```bash
# Navigate to backend folder
cd backend

# Start the server
uvicorn main:app --host 0.0.0.0 --port 8000
```

**You should see:**
```
Loading models...
Models loaded successfully!
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

**Note:** Keep this terminal open while using the application!

### Browser: Open Frontend

1. Open your preferred web browser (Chrome, Firefox, Edge, Safari)
2. Open the file: `frontend/index.html`
   - **Windows:** `E:\Project\LaunchED_Global - MANUAL\frontend\index.html`
   - **Or:** Drag and drop the file into browser
   - **Or:** Press `Ctrl+O` in browser and select the file

---

## 🧪 Test the Application

### Test 1: Classify Tab
1. Click the **Classify** tab
2. Type: `apple iphone 13 pro`
3. Click "Classify"
4. **Expected Result:** Should predict "Mobile Phones" with ~98% confidence

### Test 2: Cluster Tab
1. Click the **Cluster** tab
2. Adjust the K slider (number of clusters)
3. **Expected Result:** Should show a scatter plot with colored clusters
4. Hover over points to see product details

### Test 3: Entity Match Tab
1. Click the **Entity Match** tab
2. Click "Load Matching Pair"
3. Click "Compare"
4. **Expected Result:** Should show high similarity score (>0.70)

---

## 🌐 Access URLs

Once the backend is running, you can access:

- **Frontend UI:** `file:///E:/Project/LaunchED_Global - MANUAL/frontend/index.html`
- **Backend API:** `http://localhost:8000`
- **API Docs (Swagger):** `http://localhost:8000/docs`
- **API Stats:** `http://localhost:8000/stats`

---

## 🛑 How to Stop the Project

### Stop Backend Server:
- Go to the terminal running uvicorn
- Press `Ctrl+C`

### Close Frontend:
- Simply close the browser tab

---

## ⚙️ Advanced Options

### Run Backend on Different Port
```bash
uvicorn main:app --host 0.0.0.0 --port 9000
```
**Note:** If you change the port, update the frontend's `API_BASE` variable in `index.html`:
```javascript
const API_BASE = 'http://localhost:9000';
```

### Enable Hot Reload (Development)
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```
This will restart the server automatically when you edit `main.py`.

### Run Backend in Background
```bash
# Windows PowerShell
Start-Process python -ArgumentList "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000" -NoNewWindow

# Linux/Mac
nohup uvicorn main:app --host 0.0.0.0 --port 8000 &
```

---

## 📚 Training Models (Optional)

If you need to retrain the models or don't have the model files:

### Step 1: Install Jupyter
```bash
pip install jupyter notebook
```

### Step 2: Run Training Notebooks in Order
```bash
cd notebooks

# 1. Train the classifier
jupyter notebook 01_train_classifier.ipynb
# Run all cells → Creates: tfidf.pkl, classifier.pkl, label_encoder.pkl

# 2. Build embeddings
jupyter notebook 02_build_embeddings.ipynb
# Run all cells → Creates: embeddings.npy, umap_2d.npy, data.pkl

# 3. Analyze entity matching (optional)
jupyter notebook 03_entity_matching.ipynb
# Run all cells → Generates analysis report
```

**Time Required:** 
- Notebook 01: ~2 minutes
- Notebook 02: ~10 minutes (encoding 35k products)
- Notebook 03: ~5 minutes

---

## ❓ Troubleshooting

### Problem: "Models not found" error
**Solution:** 
- Ensure you're in the `backend` folder when running uvicorn
- Check if model files exist in `backend/models/`
- If missing, run the training notebooks

### Problem: "Port already in use"
**Solution:**
```bash
# Find what's using port 8000
netstat -ano | findstr :8000

# Kill the process (Windows)
taskkill /PID <process_id> /F

# Or use a different port
uvicorn main:app --host 0.0.0.0 --port 8001
```

### Problem: "ModuleNotFoundError"
**Solution:** Install missing package:
```bash
pip install <package_name>

# Or install all at once:
pip install fastapi uvicorn scikit-learn sentence-transformers pandas numpy joblib
```

### Problem: Frontend not connecting to backend
**Solution:**
- Check if backend is running: visit `http://localhost:8000/stats`
- If using a different port, update `API_BASE` in `frontend/index.html`
- Check browser console (F12) for CORS errors

### Problem: Slow model loading
**Expected Behavior:** First startup takes 5-10 seconds to load:
- TF-IDF model
- Classifier
- 35k product embeddings
- Sentence transformer model

This is normal! Subsequent requests are fast (<100ms).

### Problem: Warnings about scikit-learn version
**Message:** `InconsistentVersionWarning: Trying to unpickle estimator from version 1.6.1...`

**Impact:** None - models still work correctly

**Solution (optional):** Retrain models with current version:
```bash
pip install --upgrade scikit-learn
# Then run notebooks 01 and 02 again
```

---

## 🔍 Verify Installation

### Check Backend API
Open browser and visit: `http://localhost:8000/docs`

You should see Swagger API documentation with all endpoints.

### Test API Manually
```bash
# Test stats endpoint
curl http://localhost:8000/stats

# Test classify endpoint
curl -X POST http://localhost:8000/classify -H "Content-Type: application/json" -d "{\"title\":\"apple iphone 13\"}"

# Test match endpoint
curl -X POST http://localhost:8000/match -H "Content-Type: application/json" -d "{\"title_a\":\"iphone 12\",\"title_b\":\"iphone 12 pro\"}"
```

---

## 📱 Access from Other Devices (Same Network)

### Step 1: Find Your IP Address
```bash
# Windows
ipconfig
# Look for "IPv4 Address" under your active connection

# Linux/Mac
ifconfig
# Or
ip addr show
```

### Step 2: Update Frontend
Edit `frontend/index.html`, change:
```javascript
const API_BASE = 'http://localhost:8000';
```
To:
```javascript
const API_BASE = 'http://192.168.x.x:8000';  // Your actual IP
```

### Step 3: Access from Another Device
- Backend API: `http://192.168.x.x:8000`
- Frontend: Transfer `index.html` to other device and open it

---

## 📊 Project Structure

```
LaunchED_Global - MANUAL/
│
├── backend/
│   ├── main.py              ← FastAPI server (START THIS)
│   └── models/              ← ML model files (must exist)
│       ├── classifier.pkl
│       ├── data.pkl
│       ├── embeddings.npy
│       ├── label_encoder.pkl
│       ├── tfidf.pkl
│       └── umap_2d.npy
│
├── frontend/
│   └── index.html           ← Web UI (OPEN IN BROWSER)
│
├── data/
│   └── dataset.csv          ← Product data (35,311 products)
│
├── notebooks/               ← Training scripts (run if models missing)
│   ├── 01_train_classifier.ipynb
│   ├── 02_build_embeddings.ipynb
│   └── 03_entity_matching.ipynb
│
└── PROJECT_EXPLANATION.md   ← Full documentation
```

---

## ⏱️ Expected Performance

| Operation | Time |
|-----------|------|
| Backend startup | 5-10 seconds |
| Model loading | Included in startup |
| Classification request | <100ms |
| Clustering (35k products) | 1-2 seconds |
| Entity matching | <200ms |

---

## 🎯 What to Expect

### On Startup:
```
Loading models...
[Some warnings about scikit-learn versions - safe to ignore]
Models loaded successfully!
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### In Browser:
- Clean black and white dashboard
- Three tabs: Classify, Cluster, Entity Match
- Interactive visualizations
- Real-time predictions

---

## 💡 Tips

1. **Keep Backend Running:** Don't close the terminal with uvicorn
2. **Refresh Frontend:** Just refresh the browser page if something looks wrong
3. **Check API First:** Visit `/stats` endpoint to verify backend is responding
4. **Use Chrome/Firefox:** Best compatibility for Canvas visualizations
5. **Wait for Models:** First startup takes a few seconds - be patient!

---

## 📞 Quick Command Reference

```bash
# Navigate to project
cd "E:\Project\LaunchED_Global - MANUAL"

# Start backend
cd backend
uvicorn main:app --host 0.0.0.0 --port 8000

# Stop backend
Ctrl+C

# Check if running
curl http://localhost:8000/stats

# Install dependencies
pip install fastapi uvicorn scikit-learn sentence-transformers pandas numpy joblib

# Upgrade packages
pip install --upgrade fastapi uvicorn scikit-learn
```

---

## ✅ Success Checklist

- [ ] Python 3.8+ installed
- [ ] All dependencies installed (`pip install ...`)
- [ ] Model files exist in `backend/models/`
- [ ] Backend server started successfully
- [ ] Can access `http://localhost:8000/stats` in browser
- [ ] Frontend opens in browser
- [ ] Classification test works
- [ ] Clustering visualization appears
- [ ] Entity matching returns similarity scores

---

## 🎉 You're Ready!

If you see the Product Intelligence Dashboard in your browser and can classify products, **congratulations!** Your project is running successfully.

**For CV/Portfolio:**
- Take screenshots of the working dashboard
- Note the 98%+ classification accuracy
- Mention 35,311 products analyzed
- Highlight the ML techniques used (TF-IDF, Logistic Regression, Sentence Transformers, K-Means, UMAP)

---

**Need help?** Check the troubleshooting section or refer to `PROJECT_EXPLANATION.md` for detailed technical documentation.

**Want to customize?** Edit `frontend/index.html` for UI changes or `backend/main.py` for API modifications.
