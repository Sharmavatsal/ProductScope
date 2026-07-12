# 🚀 Quick Start - LaunchedGlobal

## 3 Simple Steps to Run:

### 1️⃣ Start Backend
Open terminal and run:
```bash
cd backend
uvicorn main:app --host 0.0.0.0 --port 8000
```

Wait for: `Models loaded successfully!`

### 2️⃣ Open Frontend
Open `frontend/index.html` in your web browser

### 3️⃣ Test It!
- Click **Classify** tab
- Type: `apple iphone 13 pro`
- Click "Classify"
- See result: "Mobile Phones" (98% confidence)

---

## ✅ Done!

**Backend:** http://localhost:8000  
**Frontend:** Open `index.html` in browser  
**API Docs:** http://localhost:8000/docs  

**Stop:** Press `Ctrl+C` in terminal

---

## ❓ Problems?

**"Module not found":**
```bash
pip install fastapi uvicorn scikit-learn sentence-transformers pandas numpy joblib
```

**"Port already in use":**
```bash
uvicorn main:app --port 8001
```

**Need more help?** See `HOW_TO_RUN.md`
