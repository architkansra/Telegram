# AI workflows

# Designing Efficient AI Workflows: A Practical Guide

When I first started building machine‑learning systems, I spent a lot of time chasing the “perfect” architecture instead of focusing on the parts that actually move the needle. Over the years I’ve distilled a handful of patterns that keep projects on track, reduce wasted effort, and make it easier to hand off a model from research to production. Below is a step‑by‑step workflow that I use in almost every project, along with the tools I trust and a candid note about what still frustrates me.

---

## 1. Problem Definition & Success Metrics

| Step | What to Do | Tool/Technique | Why It Matters |
|------|------------|----------------|----------------|
| 1.1 | Write a concise problem statement | Plain text, Google Docs | Ensures everyone shares the same goal. |
| 1.2 | Define primary KPI (e.g., F1‑score > 0.78, latency < 120 ms) | KPI sheet in Excel | Gives a concrete target to aim for. |
| 1.3 | Map out constraints (budget, compute, data privacy) | Constraint checklist | Prevents late‑stage pivots. |

> **Trade‑off:** Over‑focusing on a single KPI can blind you to secondary signals like model fairness or explainability. Balance is key.

---

## 2. Data Acquisition & Curation

| Step | What to Do | Tool/Technique | Notes |
|------|------------|----------------|-------|
| 2.1 | Collect raw data from existing sources (APIs, logs, public datasets) | Python scripts, `requests`, `pandas` | Use a versioned storage (S3, GCS) to track changes. |
| 2.2 | Clean and deduplicate | `pandas`, `dedupe` | Aim for < 5 % missing data before modeling. |
| 2.3 | Label or annotate | Label Studio, Prodigy | For 10k labeled samples, allocate 2–3 days of human effort. |
| 2.4 | Split into train/val/test (70/15/15) | `sklearn.model_selection.train_test_split` | Keep the test set untouched until final evaluation. |

---

## 3. Feature Engineering & Selection

1. **Baseline Feature Set**  
   * Use domain‑driven features first (e.g., transaction amount, user age).  
   * Encode categorical variables with `category_encoders.BinaryEncoder`.  
2. **Automated Feature Generation**  
   * Apply `Featuretools` to create relational features automatically.  
   * Keep the feature count under 200 to avoid overfitting.  
3. **Feature Importance Analysis**  
   * Train a random forest (`sklearn.ensemble.RandomForestClassifier`) and extract feature importances.  
   * Drop features with importance < 0.001.

---

## 4. Model Prototyping

| Model | Typical Hyperparameters | Training Time (single GPU) |
|-------|------------------------|----------------------------|
| XGBoost | `n_estimators=500`, `max_depth=6` | ~5 min |
| LightGBM | `num_leaves=31`, `learning_rate=0.05` | ~4 min |
| Small CNN (image) | `epochs=20`, `batch_size=64` | ~30 min |
| BERT‑style (text) | `epochs=3`, `batch_size=16` | ~45 min |

Use `mlflow` to log hyperparameters, metrics, and artifact storage. Keep a separate experiment folder for each algorithm; this makes it trivial to compare results later.

---

## 5. Validation & Hyperparameter Tuning

1. **Cross‑validation**  
   * Use stratified 5‑fold CV for classification tasks.  
2. **Bayesian Optimization**  
   * `optuna` with a 200‑trial budget.  
3. **Early Stopping**  
   * Monitor validation loss; stop if no improvement after 5 epochs.

Always keep a “hold‑out” validation set that is *never* touched during tuning.

---

## 6. Model Evaluation & Interpretation

| Metric | When to Use | Tool |
|--------|-------------|------|
| Accuracy | Simple classification | `sklearn.metrics.accuracy_score` |
| F1‑score | Imbalanced classes | `sklearn.metrics.f1_score` |
| ROC‑AUC | Probabilistic outputs | `sklearn.metrics.roc_auc_score` |
| SHAP | Feature impact | `shap.TreeExplainer` |

Generate a single PDF report that includes:

* Confusion matrix heatmap  
* ROC curve with AUC  
* SHAP summary plot  
* Runtime and resource usage

---

## 7. Deployment Preparation

1. **Containerization**  
   * Dockerfile: `FROM python:3.9-slim`, install `torch`, `scikit-learn`, `mlflow`.  
2. **Model Serialization**  
   * Use `joblib.dump` for scikit‑learn, `torch.save` for PyTorch.  
3. **API Layer**  
   * FastAPI endpoint: `/predict` that accepts JSON and returns JSON.  
4. **CI/CD**  
   * GitHub Actions: lint → test → build image → push to registry → deploy to Kubernetes.  
5. **Monitoring**  
   * Prometheus metrics for latency, error rate.  
   * Log model predictions to S3 for drift analysis.

---

## 8. Post‑Deployment Monitoring & Maintenance

| Check | Frequency | Tool |
|-------|-----------|------|
| Prediction drift | Weekly | `River` or custom drift detection script |
| Model performance | Monthly | `mlflow` dashboards |
| Resource usage | Continuous | `Kube-state-metrics` |

When drift is detected, trigger an automatic retraining pipeline that pulls the latest data, re‑runs the feature engineering, and redeploys the model.

---

## 9. Documentation & Knowledge Transfer

* **README** in the repo: high‑level overview, dependencies, run scripts.  
* **Model Card**: includes intended use, performance, limitations, ethical considerations.  
* **Slide deck**: 10 slides summarizing the pipeline, to hand off to stakeholders.

---

## 10. Honest Limitation

The biggest bottleneck in my experience is **labeling data at scale**. Even with automated tools, a human in the loop is essential for high‑quality labels. For domains where expertise is scarce, the cost and time to acquire labeled data can outweigh the benefits of sophisticated modeling. In such cases, I lean toward semi‑supervised or self‑supervised methods, accepting a slightly lower performance in exchange for faster iteration.

---

### Final Thought

An AI workflow isn’t a one‑size‑fits‑all recipe. It’s a living framework that should evolve with your data, your team, and your business goals. By anchoring each step in concrete tools and clear metrics, you give yourself a reliable compass—no matter when the next article is read.
