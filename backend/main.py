from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from contextlib import asynccontextmanager
import joblib
import numpy as np
from sklearn.cluster import MiniBatchKMeans
from sklearn.metrics import silhouette_score
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd

# Global variables for models
tfidf = None
classifier = None
label_encoder = None
embeddings = None
umap_2d = None
data = None
sentence_model = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Load all models at startup
    global tfidf, classifier, label_encoder, embeddings, umap_2d, data, sentence_model
    
    print("Loading models...")
    tfidf = joblib.load('models/tfidf.pkl')
    classifier = joblib.load('models/classifier.pkl')
    label_encoder = joblib.load('models/label_encoder.pkl')
    embeddings = np.load('models/embeddings.npy')
    umap_2d = np.load('models/umap_2d.npy')
    data = joblib.load('models/data.pkl')
    sentence_model = SentenceTransformer('all-MiniLM-L6-v2')
    print("Models loaded successfully!")
    
    yield
    
    # Cleanup (if needed)
    print("Shutting down...")

app = FastAPI(lifespan=lifespan)

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ClassifyRequest(BaseModel):
    title: str

class MatchRequest(BaseModel):
    title_a: str
    title_b: str

@app.post("/classify")
def classify(req: ClassifyRequest):
    # Transform with TF-IDF
    X = tfidf.transform([req.title])
    
    # Get probabilities
    proba = classifier.predict_proba(X)[0]
    
    # Get predicted class
    pred_idx = proba.argmax()
    predicted = label_encoder.classes_[pred_idx]
    confidence = float(proba[pred_idx])
    
    # Build scores for all classes
    scores = [
        {"category": label_encoder.classes_[i], "score": float(proba[i])}
        for i in range(len(label_encoder.classes_))
    ]
    scores.sort(key=lambda x: x["score"], reverse=True)
    
    return {
        "predicted": predicted,
        "confidence": confidence,
        "scores": scores
    }

@app.get("/clusters")
def clusters(k: int = 10):
    # Run MiniBatchKMeans on precomputed embeddings
    kmeans = MiniBatchKMeans(n_clusters=k, random_state=42, batch_size=1000)
    cluster_labels = kmeans.fit_predict(embeddings)
    
    # Compute silhouette score (sample for speed)
    sample_size = min(5000, len(embeddings))
    sample_idx = np.random.choice(len(embeddings), sample_size, replace=False)
    silhouette = float(silhouette_score(
        embeddings[sample_idx],
        cluster_labels[sample_idx],
        metric='cosine',
        sample_size=None
    ))
    
    # Build points array
    points = []
    for i in range(len(data)):
        points.append({
            "x": float(umap_2d[i, 0]),
            "y": float(umap_2d[i, 1]),
            "cluster": int(cluster_labels[i]),
            "category": data.iloc[i]['Category Label'],
            "title": data.iloc[i]['Product Title']
        })
    
    return {
        "points": points,
        "silhouette": silhouette
    }

@app.post("/match")
def match(req: MatchRequest):
    # Encode both titles
    emb = sentence_model.encode([req.title_a, req.title_b], convert_to_numpy=True)
    
    # Compute cosine similarity
    sim = float(cosine_similarity([emb[0]], [emb[1]])[0, 0])
    
    # Find shared tokens (simple word-level)
    tokens_a = set(req.title_a.lower().split())
    tokens_b = set(req.title_b.lower().split())
    shared = sorted(list(tokens_a & tokens_b))
    
    return {
        "similarity": sim,
        "shared_tokens": shared
    }

@app.get("/stats")
def stats():
    category_counts = data['Category Label'].value_counts().to_dict()
    category_list = [{"category": k, "count": int(v)} for k, v in category_counts.items()]
    
    # Count unique merchants from data
    df_full = pd.read_csv('../data/dataset.csv')
    df_full.columns = df_full.columns.str.strip()
    num_merchants = df_full['Merchant ID'].nunique()
    
    return {
        "total": len(data),
        "categories": len(category_counts),
        "merchants": num_merchants,
        "category_counts": category_list
    }
