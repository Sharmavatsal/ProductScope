# Product Intelligence Dashboard - Complete Explanation

## 📋 Table of Contents
1. [What is this project?](#what-is-this-project)
2. [The Dataset](#the-dataset)
3. [The Three ML Tasks](#the-three-ml-tasks)
4. [Project Architecture](#project-architecture)
5. [How Each Component Works](#how-each-component-works)
6. [Technical Concepts Explained](#technical-concepts-explained)
7. [Common Questions & Answers](#common-questions--answers)

---

## What is this project?

This is a **Product Intelligence Dashboard** that uses machine learning to analyze product data from PriceRunner (a price comparison website). It helps answer three key questions:

1. **"What category does this product belong to?"** (Classification)
2. **"How are products grouped together?"** (Clustering)
3. **"Are these two product listings the same item?"** (Entity Matching)

Think of it like a smart assistant that can:
- Read a product title and tell you if it's a phone, TV, or washing machine
- Visualize how similar products cluster together
- Determine if two different merchant listings are selling the same product

---

## The Dataset

**File:** `data/dataset.csv`  
**Size:** 35,311 product offers

### What's in the data?

| Column | What it means | Example |
|--------|---------------|---------|
| Product ID | Unique number for each listing | 1, 2, 3... |
| Product Title | The product name (cleaned) | "apple iphone 13 pro 128gb" |
| Merchant ID | Which store is selling it | 1, 2, 3... |
| Cluster ID | Products that are the same item | Same ID = same product |
| Category Label | What type of product | "Mobile Phones", "TVs" |

### The 10 Categories:
1. Mobile Phones (4,081 products)
2. TVs (3,564 products)
3. CPUs (3,862 products)
4. Digital Cameras (2,697 products)
5. Microwaves (2,342 products)
6. Dishwashers (3,424 products)
7. Washing Machines (4,044 products)
8. Freezers (2,212 products)
9. Fridge Freezers (5,501 products)
10. Fridges (3,584 products)

### Key Insight:
Multiple merchants can sell the same product. For example:
- "apple iphone 8 plus 64gb silver" (Merchant 1)
- "apple iphone 8 plus 64 gb spacegrau" (Merchant 2)

Both have the same **Cluster ID** because they're the same physical product, just listed differently.

---

## The Three ML Tasks

### Task 1: Product Classification
**Goal:** Given a product title, predict its category

**How it works:**
1. Convert text to numbers using TF-IDF (Term Frequency-Inverse Document Frequency)
2. Train a Logistic Regression model
3. Model learns patterns like "iphone" → Mobile Phones, "samsung tv" → TVs

**Example:**
- Input: "sony 55 inch 4k television"
- Output: "TVs" (with 94% confidence)

---

### Task 2: Product Clustering
**Goal:** Group similar products together and visualize them

**How it works:**
1. Convert product titles to embeddings (dense vectors that capture meaning)
2. Use UMAP to reduce dimensions from 384 → 2 (for visualization)
3. Apply K-Means clustering to group similar products
4. Display on a 2D scatter plot

**Example:**
All iPhones cluster together, all Samsung TVs cluster together, etc.

**Why it's useful:**
- Discover product relationships
- Find outliers or mislabeled products
- Understand market structure

---

### Task 3: Entity Matching
**Goal:** Determine if two product listings are the same item

**How it works:**
1. Convert both titles to embeddings
2. Calculate cosine similarity (0 = completely different, 1 = identical)
3. Use a threshold (e.g., 0.85) to decide match/no-match

**Example:**
- Title A: "apple iphone 12 64gb black"
- Title B: "apple iphone 12 64 gb schwarz"
- Similarity: 0.91 → **MATCH** (same product, different language)

**Why it's useful:**
- Merge duplicate listings
- Price comparison across merchants
- Inventory management

---

## Project Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    USER INTERFACE (Frontend)                 │
│                     frontend/index.html                      │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │   Classify   │  │   Cluster    │  │ Entity Match │     │
│  │     Tab      │  │     Tab      │  │     Tab      │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
└─────────────────────────────────────────────────────────────┘
                            ↕ HTTP Requests
┌─────────────────────────────────────────────────────────────┐
│                    API SERVER (Backend)                      │
│                      backend/main.py                         │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │ POST /classify│  │ GET /clusters│  │ POST /match  │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
└─────────────────────────────────────────────────────────────┘
                            ↕ Loads Models
┌─────────────────────────────────────────────────────────────┐
│                   ML MODELS (Artifacts)                      │
│                    backend/models/                           │
│  • tfidf.pkl          • embeddings.npy                      │
│  • classifier.pkl     • umap_2d.npy                         │
│  • label_encoder.pkl  • data.pkl                            │
└─────────────────────────────────────────────────────────────┘
                            ↑ Created by
┌─────────────────────────────────────────────────────────────┐
│                 TRAINING NOTEBOOKS (One-time)                │
│                      notebooks/                              │
│  01_train_classifier.ipynb → 02_build_embeddings.ipynb     │
│                            → 03_entity_matching.ipynb        │
└─────────────────────────────────────────────────────────────┘
```

---

## How Each Component Works

### 1. Notebooks (Training Phase - Run Once)

#### `01_train_classifier.ipynb`
**Purpose:** Train the category prediction model

**Steps:**
1. Load dataset
2. Convert titles to TF-IDF features (30,000 features, 1-2 word combinations)
3. Split data 80/20 (train/test)
4. Train Logistic Regression
5. Evaluate accuracy
6. Save 3 files: `tfidf.pkl`, `classifier.pkl`, `label_encoder.pkl`

**Output:** Model that can predict categories from text

---

#### `02_build_embeddings.ipynb`
**Purpose:** Create embeddings for clustering and matching

**Steps:**
1. Load dataset
2. Use SentenceTransformer ('all-MiniLM-L6-v2') to encode all 35k titles
3. Each title → 384-dimensional vector
4. Run UMAP to compress 384D → 2D for visualization
5. Save 3 files: `embeddings.npy`, `umap_2d.npy`, `data.pkl`

**Output:** Vector representations of all products

**Why this takes time:** Encoding 35k titles takes 5-10 minutes

---

#### `03_entity_matching.ipynb`
**Purpose:** Analyze how well similarity matching works

**Steps:**
1. Load embeddings
2. Sample 200 products from 2 categories
3. Calculate similarity between all pairs
4. Test different thresholds (0.70 to 0.98)
5. Find optimal threshold that maximizes F1 score
6. Show examples of correct and incorrect matches

**Output:** Analysis report with precision/recall curves

---

### 2. Backend (API Server)

#### `backend/main.py`
**Purpose:** Serve ML models via HTTP API

**Key Features:**
- **Startup:** Loads all models once (not per request - efficient!)
- **CORS:** Allows frontend to make requests
- **4 Endpoints:**

##### `POST /classify`
```json
Request:  {"title": "apple iphone 13"}
Response: {
  "predicted": "Mobile Phones",
  "confidence": 0.94,
  "scores": [
    {"category": "Mobile Phones", "score": 0.94},
    {"category": "TVs", "score": 0.02},
    ...
  ]
}
```

##### `GET /clusters?k=10`
```json
Response: {
  "points": [
    {"x": 1.2, "y": 3.4, "cluster": 0, "category": "Mobile Phones", "title": "..."},
    ...
  ],
  "silhouette": 0.61
}
```
- Runs K-Means clustering on precomputed embeddings
- Returns 2D coordinates for visualization
- Silhouette score measures cluster quality (higher = better)

##### `POST /match`
```json
Request:  {
  "title_a": "apple iphone 12 black",
  "title_b": "apple iphone 12 schwarz"
}
Response: {
  "similarity": 0.91,
  "shared_tokens": ["apple", "iphone", "12"]
}
```

##### `GET /stats`
```json
Response: {
  "total": 35311,
  "categories": 10,
  "merchants": 306,
  "category_counts": [...]
}
```

---

### 3. Frontend (User Interface)

#### `frontend/index.html`
**Purpose:** Single-page web app for interacting with ML models

**Design:** Minimal black & white aesthetic

**Three Tabs:**

##### Tab 1: Classify
- Text input for product title
- "Classify" button
- Shows predicted category + confidence
- Bar chart of all category scores
- Example chips for quick testing

##### Tab 2: Cluster
- Sidebar controls:
  - K slider (3-20 clusters)
  - Color by: cluster or true category
  - Silhouette score display
- Main area: Canvas scatter plot
- Hover tooltip shows product details
- Samples 500 points for performance

##### Tab 3: Entity Match
- Two text areas for product titles
- "Compare" button
- Shows similarity score (large number)
- Progress bar (white = high, gray = medium, dark = low)
- Threshold slider (adjustable match cutoff)
- Verdict: "Same Product" or "Different Products"
- Shared tokens display
- Preset buttons for testing

---

## Technical Concepts Explained

### TF-IDF (Term Frequency-Inverse Document Frequency)
**What it is:** Converts text to numbers

**How it works:**
- Counts word frequency in each document
- Weights words by how rare they are
- Common words (like "the") get low scores
- Rare, distinctive words get high scores

**Example:**
- "apple iphone 13" → [0.0, 0.8, 0.9, 0.7, 0.0, ...]
- Each number represents a word's importance

---

### Embeddings (Sentence Transformers)
**What it is:** Dense vector representation of text meaning

**How it works:**
- Neural network trained on millions of sentences
- Converts text to 384 numbers
- Similar meanings → similar vectors

**Example:**
- "iphone 13 pro" → [0.23, -0.45, 0.67, ...]
- "iphone 13 professional" → [0.24, -0.44, 0.68, ...] (very similar!)

**Why better than TF-IDF:**
- Captures semantic meaning
- "phone" and "mobile" are close in embedding space
- Works across languages

---

### UMAP (Uniform Manifold Approximation and Projection)
**What it is:** Dimensionality reduction for visualization

**Why we need it:**
- Embeddings have 384 dimensions
- Humans can only see 2D or 3D
- UMAP compresses 384D → 2D while preserving structure

**How it works:**
- Finds nearest neighbors in high-dimensional space
- Projects to 2D while keeping neighbors close
- Similar products stay close in 2D plot

---

### K-Means Clustering
**What it is:** Unsupervised grouping algorithm

**How it works:**
1. Pick K random cluster centers
2. Assign each point to nearest center
3. Move centers to average of assigned points
4. Repeat until stable

**Parameters:**
- `n_clusters`: How many groups (we let user choose 3-20)
- `random_state`: Seed for reproducibility

---

### Cosine Similarity
**What it is:** Measure of vector similarity

**Formula:** 
```
similarity = (A · B) / (||A|| × ||B||)
```

**Range:** 
- 0 = completely different
- 1 = identical

**Why cosine?**
- Ignores magnitude, focuses on direction
- Works well for text embeddings
- Fast to compute

---

### Silhouette Score
**What it is:** Measure of cluster quality

**Range:** -1 to 1
- 1 = perfect clusters (tight and well-separated)
- 0 = overlapping clusters
- -1 = wrong clusters

**How it works:**
- For each point, compare distance to own cluster vs. nearest other cluster
- Average across all points

---

## Common Questions & Answers

### Q1: Why do we need both TF-IDF and embeddings?

**A:** Different strengths for different tasks:
- **TF-IDF:** Fast, interpretable, works well for classification with clear keywords
- **Embeddings:** Captures meaning, works for similarity and clustering

Classification uses TF-IDF because it's faster and categories have distinctive keywords ("iphone" → Mobile Phones).

Matching uses embeddings because it needs to understand that "black" and "schwarz" mean the same thing.

---

### Q2: Why does the embedding notebook take so long?

**A:** It's encoding 35,311 product titles through a neural network. Each title requires:
1. Tokenization (split into words)
2. Forward pass through transformer model (12 layers)
3. Pooling to get final vector

At ~100 titles/second, 35k titles takes ~6 minutes.

---

### Q3: What's the difference between Cluster ID and clustering?

**A:** 
- **Cluster ID (in dataset):** Ground truth - products that ARE the same item
- **Clustering (our algorithm):** Prediction - products that SEEM similar

We use Cluster ID to evaluate entity matching (are our similarity scores correct?).

---

### Q4: Why sample only 500 points for the scatter plot?

**A:** Performance! Drawing 35k points on canvas would be slow and cluttered. 500 points is enough to see patterns while keeping the UI responsive.

---

### Q5: What does the threshold slider do?

**A:** It sets the cutoff for "same product" vs "different products":
- Threshold 0.85: Similarity ≥ 0.85 → Match
- Threshold 0.95: Similarity ≥ 0.95 → Match (stricter)

Lower threshold = more matches (higher recall, lower precision)  
Higher threshold = fewer matches (lower recall, higher precision)

---

### Q6: Why does the backend load models at startup?

**A:** Efficiency! Loading models takes time:
- TF-IDF: ~1 second
- Classifier: ~1 second
- Embeddings: ~2 seconds
- Sentence transformer: ~3 seconds

If we loaded per request, each API call would take 7+ seconds. By loading once at startup, requests are instant.

---

### Q7: What's the difference between MiniBatchKMeans and regular KMeans?

**A:** 
- **KMeans:** Processes all data at once (memory intensive)
- **MiniBatchKMeans:** Processes in batches (faster, less memory)

For 35k products, MiniBatchKMeans is faster and gives similar results.

---

### Q8: Why are some categories harder to classify?

**A:** Depends on distinctive keywords:
- **Easy:** Mobile Phones (unique words: "iphone", "samsung galaxy")
- **Harder:** Fridges vs Fridge Freezers (similar words)

Check the classification report in notebook 01 to see per-category accuracy.

---

### Q9: Can I add more categories?

**A:** Yes, but you'd need to:
1. Get new training data with those categories
2. Re-run notebook 01 to retrain the classifier
3. Update the frontend category colors

The model learns from the data, so it can only predict categories it was trained on.

---

### Q10: What happens if I enter a product from a category not in the dataset?

**A:** The classifier will predict the closest category it knows. For example:
- Input: "nike running shoes"
- Output: Probably "Mobile Phones" or "CPUs" (wrong, but it has to pick something)

The model has no concept of "shoes" because it wasn't trained on them.

---

### Q11: Why use Logistic Regression instead of a neural network?

**A:** 
- **Faster training:** Minutes vs hours
- **Less data needed:** Works well with 35k samples
- **Interpretable:** Can see which words matter most
- **Good enough:** Achieves high accuracy for this task

For production with millions of products, you might use BERT or other transformers.

---

### Q12: What's the purpose of the entity matching notebook if the backend already does matching?

**A:** The notebook is for **analysis and optimization**:
- Find the best threshold
- Understand precision/recall tradeoffs
- Identify failure cases
- Generate evaluation metrics

The backend just uses the model; the notebook helps you understand and improve it.

---

### Q13: Can this work in other languages?

**A:** Partially:
- **Classification (TF-IDF):** No - trained on English words
- **Embeddings:** Yes - the sentence transformer supports 50+ languages

To fully support other languages, you'd need to retrain the classifier on multilingual data.

---

### Q14: How accurate is the classifier?

**A:** Run notebook 01 to see the exact accuracy. Typically:
- Overall accuracy: 85-95%
- Some categories: >95% (Mobile Phones, TVs)
- Some categories: 70-85% (similar appliances)

Check the classification report for details.

---

### Q15: What if two products have similarity 0.84 and threshold is 0.85?

**A:** They're classified as "Different Products" (just barely). This is why threshold tuning matters:
- Too low: False positives (different products marked as same)
- Too high: False negatives (same products marked as different)

Notebook 03 helps find the optimal balance.

---

## Summary

This project demonstrates three core ML tasks in e-commerce:

1. **Classification:** Automated product categorization
2. **Clustering:** Product discovery and visualization
3. **Entity Matching:** Duplicate detection and merging

**Key Technologies:**
- scikit-learn (TF-IDF, Logistic Regression, K-Means)
- sentence-transformers (Embeddings)
- UMAP (Dimensionality reduction)
- FastAPI (Backend)
- Vanilla JavaScript (Frontend)

**Workflow:**
1. Train models once (notebooks)
2. Save artifacts (pkl/npy files)
3. Load models at startup (backend)
4. Serve predictions via API
5. Interactive visualization (frontend)

**Real-world applications:**
- E-commerce product management
- Price comparison websites
- Inventory deduplication
- Search and recommendation systems

---

## Next Steps

Want to improve the project? Try:

1. **Better classification:** Use BERT instead of TF-IDF
2. **More features:** Add price, brand, specifications
3. **Active learning:** Let users correct predictions
4. **A/B testing:** Compare different thresholds in production
5. **Monitoring:** Track model performance over time
6. **Multilingual:** Support multiple languages
7. **Real-time:** Stream new products and auto-classify
8. **Explainability:** Show why a prediction was made

---

**Questions?** Check the code comments or experiment with the notebooks!
