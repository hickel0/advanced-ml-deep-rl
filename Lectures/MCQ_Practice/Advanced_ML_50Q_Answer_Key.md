# Advanced ML 50-Question MCQ - Answer Key with Explanations

**Marking Scheme:** +2 for correct, -0.5 for incorrect, 0 for unanswered

---

## Quick Reference Answer Table

| Q | Ans | Q | Ans | Q | Ans | Q | Ans | Q | Ans |
|---|-----|---|-----|---|-----|---|-----|---|-----|
| 1(a) | 2 | 2(a) | 2 | 3(a) | 2 | 4(a) | 2 | 5(a) | 2 |
| 1(b) | 4 | 2(b) | 2 | 3(b) | 3 | 4(b) | 2 | 5(b) | 2 |
| 1(c) | 2 | 2(c) | 2 | 3(c) | 2 | 4(c) | 3 | 5(c) | 2 |
| 1(d) | 3 | 2(d) | 3 | 3(d) | 4 | 4(d) | 2 | 5(d) | 2 |
| 1(e) | 2 | 2(e) | 2 | 3(e) | 2 | 4(e) | 2 | 5(e) | 2 |
| 1(f) | 2 | 2(f) | 2 | 3(f) | 3 | 4(f) | 3 | 5(f) | 3 |
| 1(g) | 2 | 2(g) | 2 | 3(g) | 3 | 4(g) | 3 | 5(g) | 2 |
| 1(h) | 2 | 2(h) | 3 | 3(h) | 3 | 4(h) | 2 | 5(h) | 2 |
|      |   | 2(i) | 2 | 3(i) | 2 |      |   | 6(a) | 2 |
|      |   | 2(j) | 2 | 3(j) | 2 |      |   | 6(b) | 2 |
|      |   |      |   |      |   |      |   | 6(c) | 2 |
|      |   |      |   |      |   |      |   | 6(d) | 2 |
|      |   |      |   |      |   |      |   | 7(a) | 2 |
|      |   |      |   |      |   |      |   | 7(b) | 3 |

---

## SECTION A: Machine Learning Foundations

### Q 1(a) - Answer: 2
**Its performance at a task improves with experience**

Mitchell's definition: A program learns from Experience E with respect to Task T and Performance measure P if performance improves with E. Learning is NOT memorization - it requires improvement in performance.

---

### Q 1(b) - Answer: 4
**Rule-based expert system**

The four components of ML are: Data, Model, Cost function, and Optimization algorithm. Rule-based expert systems are explicitly programmed with rules and do NOT learn from data - they are the opposite of machine learning.

---

### Q 1(c) - Answer: 2
**Predicting continuous valued outputs**

Regression predicts continuous values (y ∈ ℝ). Examples: house prices, stock prices, temperature. Classification predicts discrete labels, clustering groups data without labels.

---

### Q 1(d) - Answer: 3
**Customer segmentation through clustering**

Clustering is unsupervised - it has NO labels and discovers structure in data. Spam detection, house price prediction, and medical diagnosis all require labelled data (supervised learning).

---

### Q 1(e) - Answer: 2
**The input attributes representing data points**

Features are inputs (x), labels are outputs (y). Each data point is represented as a feature vector. Features are captured via sensors: pixels, words, signals, measurements.

---

### Q 1(f) - Answer: 2
**ML programs behaviour directly**

This is FALSE. ML does NOT program behaviour directly - it programs LEARNING. The behaviour emerges from learning patterns in data. This is the fundamental principle of ML.

---

### Q 1(g) - Answer: 2
**Finding similar items to a query**

Retrieval/similarity tasks involve finding items similar to a query (nearest neighbour search). This is different from classification (predicting classes) or regression (predicting values).

---

### Q 1(h) - Answer: 2
**It defines what improvement means for learning**

The performance measure P is essential because it quantifies learning. Without P, we cannot determine if the program is actually learning (improving). It makes the definition concrete and measurable.

---

## SECTION B: Data Representation

### Q 2(a) - Answer: 2
**Ordinal**

Ordinal attributes have natural ordering (e.g., education level: none < school < university) but arithmetic is meaningless. You can compare (<, =, >) but NOT add, multiply, or compute distances.

---

### Q 2(b) - Answer: 2
**x' = (x - mean) / std_dev**

Z-score normalization (standardization) transforms data to zero mean and unit variance. Min-Max scaling is (x - min) / (max - min) which maps to [0, 1].

---

### Q 2(c) - Answer: 2
**Categorical attributes**

One-hot encoding creates binary variables for each category, eliminating false ordering. It's used for categorical (no natural order) attributes. Ordinal attributes use integer encoding to preserve order.

---

### Q 2(d) - Answer: 3
**Decision Trees**

Decision Trees can work directly with categorical data because they make splits based on equality tests. Most other algorithms (logistic regression, neural networks) require numerical encoding.

---

### Q 2(e) - Answer: 2
**256 levels**

8-bit quantization provides 2^8 = 256 discrete levels. 16-bit provides 2^16 = 65,536 levels.

---

### Q 2(f) - Answer: 2
**It implies a false ordering relationship**

Integer encoding (1, 2, 3...) for categorical data implies Rock < Jazz < Pop, which is meaningless. Algorithms may treat these as ordered, degrading performance. Use one-hot encoding instead.

---

### Q 2(g) - Answer: 2
**Only when they are due to errors (sensor malfunction, data entry issues)**

If outliers are genuine data values, keep them - they contain real information. Only remove outliers caused by errors. Handle outliers BEFORE normalization.

---

### Q 2(h) - Answer: 3
**Missing Completely at Random (MCAR)**

MCAR has no pattern to missingness - purely random across entire dataset. MAR is random within a subsample. NMAR has a systematic pattern to the missing data.

---

### Q 2(i) - Answer: 2
**Ignores word order and keeps only frequency counts**

Bag-of-Words represents documents as word count vectors, completely ignoring word order and grammar. Only frequency matters. This is a key limitation but often works well.

---

### Q 2(j) - Answer: 2
**Rare words that are informative**

TF-IDF (Term Frequency-Inverse Document Frequency) upweights rare, informative words and downweights common words like "the", "of" (stopwords). Rare words carry more discriminative power.

---

## SECTION C: Feature Engineering

### Q 3(a) - Answer: 2
**Feature extraction creates NEW features while selection keeps ORIGINAL features**

Key distinction: Extraction (e.g., PCA) creates new features, losing physical meaning. Selection picks a subset of original features, maintaining interpretability.

---

### Q 3(b) - Answer: 3
**PCA projects features into a lower dimensional space**

PCA is feature EXTRACTION (not selection) - it creates new features as linear combinations of originals. It reduces dimensionality while maximizing variance preserved.

---

### Q 3(c) - Answer: 2
**Sparse sampling in high dimensional spaces making modelling difficult**

As dimensions increase, volume grows rapidly, resulting in very few instances per unit volume (sparse sampling). This makes pattern discovery and modelling very difficult.

---

### Q 3(d) - Answer: 4
**PCA methods**

PCA is feature EXTRACTION, not selection. The three feature selection methods are: Wrapper, Filter, and Embedded methods. Selection keeps original features; PCA creates new ones.

---

### Q 3(e) - Answer: 2
**The number of clusters k**

K-means requires k to be specified IN ADVANCE - this is a key limitation. The algorithm cannot determine the optimal number of clusters on its own.

---

### Q 3(f) - Answer: 3
**Euclidean distance**

K-means uses Euclidean distance to assign points to the nearest centroid. Centroids are updated as the mean of cluster members (which is optimal under Euclidean distance).

---

### Q 3(g) - Answer: 3
**Run multiple times with different initial centroids**

K-means is sensitive to initialization and can converge to local minima. Solution: Run several times with different random initial centroids and pick the result with minimum total distance.

---

### Q 3(h) - Answer: 3
**Clustering is unsupervised and finds structure without labels**

Clustering is UNSUPERVISED - no labels are used. The algorithm discovers natural groupings (sub-populations) based on feature similarity alone.

---

### Q 3(i) - Answer: 2
**Using a single characteristic for clustering**

Monothetic = single characteristic. Polythetic = multiple characteristics. These describe the basis for cluster formation.

---

### Q 3(j) - Answer: 2
**Before feature extraction/selection**

Data preparation (handling outliers, missing data) comes FIRST, before any feature engineering. Clean data is essential for subsequent steps.

---

## SECTION D: kNN and Similarity Methods

### Q 4(a) - Answer: 2
**An instance-based (lazy) learning algorithm**

kNN is lazy learning / instance-based / non-parametric. It stores all training data and makes predictions by finding nearest neighbours. No explicit model is learned.

---

### Q 4(b) - Answer: 2
**Predicts the majority class for all inputs**

When k = N (all training examples), every point has the same k neighbours (the entire training set), so the prediction is always the majority class - completely ignoring the input.

---

### Q 4(c) - Answer: 3
**Hamming distance**

Hamming distance counts mismatching positions - designed for categorical/binary features. Euclidean and Manhattan are for continuous features. You cannot use Euclidean on categories.

---

### Q 4(d) - Answer: 2
**Decreases variance and increases bias**

Increasing k smooths the decision boundary: lower variance (less sensitive to noise) but higher bias (may miss local patterns). k=1 overfits (high variance), k=N underfits (high bias).

---

### Q 4(e) - Answer: 2
**Feature scaling/normalization**

kNN is distance-based - features must be on the same scale or large-valued features dominate. Normalize to [0,1] or standardize (mean=0, variance=1).

---

### Q 4(f) - Answer: 3
**O(n) - linear in training examples**

Prediction requires computing distance to ALL training points, making it O(n). Training is O(1) - just storing data. This is "expensive prediction, cheap training."

---

### Q 4(g) - Answer: 3
**kNN assumes a linear decision boundary**

FALSE - kNN creates highly NON-LINEAR decision boundaries. 1-NN creates Voronoi cells. This is an advantage for complex decision regions.

---

### Q 4(h) - Answer: 2
**Manhattan distance**

Minkowski with p=1 is Manhattan (L1), p=2 is Euclidean (L2), p=∞ is Chebyshev (maximum coordinate difference).

---

## SECTION E: Model Evaluation

### Q 5(a) - Answer: 2
**TP / (TP + FN)**

Recall = TP / (TP + FN) = "Of all actual positives, how many did we catch?" Also called Sensitivity or True Positive Rate (TPR).

---

### Q 5(b) - Answer: 2
**The classes are imbalanced**

With 99% negative class, predicting all negative gives 99% accuracy but is useless. Use precision, recall, F1, or AUC-ROC for imbalanced datasets.

---

### Q 5(c) - Answer: 2
**They use different components of the confusion matrix**

Precision = TP/(TP+FP), Specificity = TN/(TN+FP). They measure different things: Precision is about positive predictions, Specificity is about negative cases.

---

### Q 5(d) - Answer: 2
**True Positive Rate vs False Positive Rate**

ROC plots TPR (y-axis) vs FPR (x-axis) across classification thresholds. AUC-ROC provides threshold-independent performance evaluation.

---

### Q 5(e) - Answer: 2
**Low training error and high test error**

Overfitting = model memorizes training data but fails to generalize. Low training error + high test error. Underfitting = high error on both.

---

### Q 5(f) - Answer: 3
**Mean Squared Error (MSE)**

MSE squares errors, heavily penalizing large errors (outliers). MAE and MAD are more robust. Correlation measures relationship, not error magnitude.

---

### Q 5(g) - Answer: 2
**(FP + FN) / (TP + TN + FP + FN)**

Error = (wrong predictions) / (total predictions) = (FP + FN) / Total. This equals 1 - Accuracy.

---

### Q 5(h) - Answer: 2
**Underfitting**

High bias = oversimplified model = underfitting. High variance = overfitting. Bias-variance trade-off is fundamental to model selection.

---

## SECTION F: Ensemble Methods

### Q 6(a) - Answer: 2
**Variance**

Bagging trains independent models on bootstrap samples and averages them. Averaging reduces variance (not bias). Random Forest = bagging + feature randomness.

---

### Q 6(b) - Answer: 2
**Models are trained sequentially, focusing on previous errors**

Boosting is SEQUENTIAL - each model focuses on examples the previous models got wrong. This reduces bias. Bagging is parallel; Boosting is sequential.

---

### Q 6(c) - Answer: 2
**Sampling with replacement**

Bootstrap = sampling WITH replacement. This creates diversity among datasets. Students often confuse this with "without replacement."

---

### Q 6(d) - Answer: 2
**Improves performance only if each classifier is better than random (p > 0.5)**

Condorcet's Jury Theorem: If p > 0.5, more classifiers → accuracy → 1. If p < 0.5, more classifiers make it WORSE. Ensemble only helps with better-than-random learners.

---

## SECTION G: Recommender Systems

### Q 7(a) - Answer: 2
**Behavior and preferences of similar users**

Collaborative Filtering uses user behavior (ratings, purchases, clicks) - no item content needed. "People who bought this also bought..." Content-based uses item metadata.

---

### Q 7(b) - Answer: 3
**Jaccard similarity**

Jaccard is for binary data (purchased/not purchased, clicked/not clicked). Pearson and Cosine are for rating data (continuous). Choose metric based on data type.

---

## Score Calculation

- **Correct answers:** Count × 2 = ___
- **Incorrect answers:** Count × (-0.5) = ___
- **Total Score:** ___ / 100

---

## Key Patterns to Remember

1. **Unsupervised vs Supervised:** Clustering = unsupervised (no labels)
2. **Parametric vs Non-parametric:** kNN = non-parametric (no model)
3. **Sequential vs Parallel:** Boosting = sequential, Bagging = parallel
4. **Extraction vs Selection:** Extraction = new features, Selection = original features
5. **Bias vs Variance:** High k = high bias, Low k = high variance
6. **Distance metrics:** Euclidean for continuous, Hamming for categorical

---

*Good luck with your preparation!*
