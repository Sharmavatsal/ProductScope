# ProductIQ - AI-Powered Product Intelligence Platform

🎯 Machine learning dashboard for e-commerce product classification, clustering, and entity matching.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)
![ML](https://img.shields.io/badge/ML-scikit--learn-orange.svg)

## 🌟 Features

- 🔍 **Product Classification** - Automatic category prediction with 98%+ accuracy using TF-IDF + Logistic Regression
- 📊 **Product Clustering** - K-Means clustering with interactive 2D visualization (UMAP dimensionality reduction)
- 🔗 **Entity Matching** - Semantic similarity matching across languages using sentence transformers
- 📈 **Analytics Dashboard** - Real-time insights on 35,311 products across 10 categories

## 🎬 Demo

![Dashboard](screenshots/dashboard.png)

## 🛠 Tech Stack

### Backend
- **Framework:** FastAPI
- **ML Libraries:** scikit-learn, sentence-transformers
- **Models:** Logistic Regression, K-Means, UMAP
- **Embeddings:** all-MiniLM-L6-v2 (Sentence Transformers)

### Frontend
- **Pure:** Vanilla JavaScript, HTML5, CSS3
- **Visualization:** Canvas API
- **Design:** Dark minimalist UI

### Dataset
- **Size:** 35,311 product offers
- **Categories:** 10 (Mobile Phones, TVs, CPUs, Cameras, Appliances)
- **Merchants:** 306 different sellers
- **Source:** PriceRunner product catalog

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Train Models (First Time Only)
```bash
# Run notebooks in order:
jupyter notebook notebooks/01_train_classifier.ipynb
jupyter notebook notebooks/02_build_embeddings.ipynb
```

Models will be saved to `backend/models/`

### 3. Start Backend
```bash
cd backend
uvicorn main:app --host 0.0.0.0 --port 8000
```

### 4. Start Frontend
```bash
python run_frontend.py
```

### 5. Open Browser
```
http://localhost:5173
```

## 📊 Performance

| Operation | Time |
|-----------|------|
| Classification | <100ms per request |
| Clustering | 1-2 seconds (35K products) |
| Entity Matching | <200ms per comparison |
| Model Loading | 5-10 seconds at startup |

## 🎯 Use Cases

1. **E-commerce Product Management**
   - Automatically categorize new products
   - Detect duplicate listings across merchants
   - Merge product catalogs

2. **Price Comparison**
   - Match identical products from different sellers
   - Cross-language product matching

3. **Data Analysis**
   - Discover product relationships
   - Visualize market structure
   - Identify outliers and mislabeled products

## 📚 Documentation

- 📖 [Complete Setup Guide](HOW_TO_RUN.md)
- 🚀 [Quick Start](QUICK_START.md)
- 📚 [Technical Deep Dive](PROJECT_EXPLANATION.md)
- 🐙 [GitHub Setup](GITHUB_SETUP.md)

## 🧪 API Endpoints

### Classification
```bash
POST /classify
{
  "title": "apple iphone 13 pro"
}

Response:
{
  "predicted": "Mobile Phones",
  "confidence": 0.982,
  "scores": [...]
}
```

### Clustering
```bash
GET /clusters?k=10

Response:
{
  "points": [...],
  "silhouette": 0.61
}
```

### Entity Matching
```bash
POST /match
{
  "title_a": "apple iphone 12 64gb black",
  "title_b": "apple iphone 12 64 gb schwarz"
}

Response:
{
  "similarity": 0.91,
  "shared_tokens": ["apple", "iphone", "12"]
}
```

### Statistics
```bash
GET /stats

Response:
{
  "total": 35311,
  "categories": 10,
  "merchants": 306,
  "category_counts": [...]
}
```

## 🔬 ML Pipeline

### 1. Product Classification
- **Features:** TF-IDF (30,000 features, 1-2 word n-grams)
- **Model:** Logistic Regression
- **Accuracy:** 98%+ on test data
- **Inference:** <100ms per product

### 2. Product Embeddings
- **Model:** all-MiniLM-L6-v2 (Sentence Transformers)
- **Dimensions:** 384D → 2D (UMAP)
- **Purpose:** Clustering and similarity matching

### 3. Entity Matching
- **Method:** Cosine similarity on embeddings
- **Threshold:** 0.85 (tunable)
- **Cross-lingual:** Works across languages

### 4. Clustering
- **Algorithm:** MiniBatch K-Means
- **Range:** 3-20 clusters
- **Evaluation:** Silhouette score

## 📁 Project Structure

```
productiq/
├── backend/
│   ├── main.py              # FastAPI server
│   └── models/              # ML models (excluded from Git)
│       ├── classifier.pkl
│       ├── embeddings.npy
│       ├── tfidf.pkl
│       └── ...
├── frontend/
│   └── index.html           # Web dashboard
├── data/
│   └── dataset.csv          # Product data (35K products)
├── notebooks/               # Model training
│   ├── 01_train_classifier.ipynb
│   ├── 02_build_embeddings.ipynb
│   └── 03_entity_matching.ipynb
├── run_frontend.py          # Frontend server
├── requirements.txt         # Python dependencies
└── README.md
```

## 🎓 Model Training

### Training Classifier (Notebook 01)
- Load dataset
- TF-IDF vectorization (30K features)
- Train Logistic Regression
- Evaluate accuracy
- Save: `tfidf.pkl`, `classifier.pkl`, `label_encoder.pkl`

**Time:** ~2 minutes

### Building Embeddings (Notebook 02)
- Load dataset
- Encode with Sentence Transformer
- Apply UMAP for visualization
- Save: `embeddings.npy`, `umap_2d.npy`, `data.pkl`

**Time:** ~10 minutes (35K products)

### Entity Matching Analysis (Notebook 03)
- Sample products
- Calculate similarity scores
- Find optimal threshold
- Generate evaluation report

**Time:** ~5 minutes

## 🐛 Troubleshooting

### Models Not Found
Run the training notebooks to generate model files:
```bash
jupyter notebook notebooks/01_train_classifier.ipynb
jupyter notebook notebooks/02_build_embeddings.ipynb
```

### Port Already in Use
```bash
# Use different port
uvicorn main:app --port 8001
```

### CORS Issues
Make sure to use `run_frontend.py` instead of opening `index.html` directly.

### scikit-learn Version Warning
Safe to ignore. For production, retrain with current version:
```bash
pip install --upgrade scikit-learn
# Re-run training notebooks
```

## 🤝 Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Commit changes
4. Push to branch
5. Submit Pull Request

## 📄 License

MIT License - see [LICENSE](LICENSE) file

## 👨‍💻 Author

**Your Name**
- GitHub: [@yourusername](https://github.com/yourusername)
- LinkedIn: [Your Profile](https://linkedin.com/in/yourprofile)
- Email: your.email@example.com

## 🙏 Acknowledgments

- **Dataset:** PriceRunner product catalog
- **Models:** scikit-learn, sentence-transformers
- **Embeddings:** all-MiniLM-L6-v2
- **Framework:** FastAPI

## 📊 Results

- ✅ 98%+ classification accuracy
- ✅ <100ms inference time
- ✅ Cross-language entity matching
- ✅ Real-time clustering visualization
- ✅ 35,311 products analyzed

## 🔮 Future Enhancements

- [ ] Add more product categories
- [ ] Implement deep learning classifier (BERT)
- [ ] Add user authentication
- [ ] Deploy to cloud (AWS/GCP)
- [ ] Create REST API documentation (Swagger)
- [ ] Add price trend analysis
- [ ] Implement recommendation system
- [ ] Mobile app version

## 📈 Stats

![GitHub stars](https://img.shields.io/github/stars/yourusername/productiq?style=social)
![GitHub forks](https://img.shields.io/github/forks/yourusername/productiq?style=social)
![GitHub issues](https://img.shields.io/github/issues/yourusername/productiq)

---

⭐ **Star this repo** if you find it useful!

🔗 **Share** with others who might benefit from it!

📧 **Questions?** Open an issue or reach out!
