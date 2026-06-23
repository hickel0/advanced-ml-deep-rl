# Advanced Machine Learning - MCQ Examination

**Total Questions:** 50
**Total Marks:** 100 (2 marks per question)
**Negative Marking:** -0.5 marks for each wrong answer
**Duration:** 90 minutes

---

## Instructions
- Each question has ONE correct answer
- Wrong answers attract negative marking (-0.5)
- Unanswered questions carry no penalty
- Read each question carefully before answering

---

## SECTION A: Machine Learning Foundations (Questions 1-8)

### Q 1(a)
According to Mitchell's formal definition, a program is said to learn if:
1. It can memorize all training examples perfectly
2. Its performance at a task improves with experience
3. It can execute faster with more data
4. It produces outputs without any input data

### Q 1(b)
Which of the following is NOT a component of a machine learning system?
1. Data
2. Cost function
3. Optimization algorithm
4. Rule-based expert system

### Q 1(c)
In machine learning, regression tasks involve:
1. Predicting discrete class labels
2. Predicting continuous valued outputs
3. Grouping similar data points together
4. Finding the shortest path between nodes

### Q 1(d)
Which of the following is an example of an unsupervised learning task?
1. Spam detection
2. House price prediction
3. Customer segmentation through clustering
4. Medical diagnosis classification

### Q 1(e)
In the context of ML, features are:
1. The output labels we want to predict
2. The input attributes representing data points
3. The parameters of the model
4. The evaluation metrics

### Q 1(f)
Which statement about machine learning is FALSE?
1. ML solves problems difficult to hard-code rules for
2. ML programs behaviour directly
3. ML learns patterns from data
4. Feature representation affects algorithm success

### Q 1(g)
A retrieval task in machine learning is best described as:
1. Predicting the class of a new instance
2. Finding similar items to a query
3. Estimating a continuous value
4. Assigning cluster labels to data

### Q 1(h)
The performance measure P in Mitchell's definition is essential because:
1. It determines the type of model to use
2. It defines what improvement means for learning
3. It specifies the data collection method
4. It controls the optimization algorithm

---

## SECTION B: Data Representation (Questions 9-18)

### Q 2(a)
Which type of attribute has a natural ordering but should NOT have arithmetic operations performed on it?
1. Categorical
2. Ordinal
3. Numeric
4. Binary

### Q 2(b)
The correct formula for Z-score normalization is:
1. x' = (x - min) / (max - min)
2. x' = (x - mean) / std_dev
3. x' = x / max
4. x' = (x - median) / IQR

### Q 2(c)
One-hot encoding is most appropriate for:
1. Ordinal attributes
2. Categorical attributes
3. Numeric attributes
4. Continuous attributes

### Q 2(d)
Which ML algorithm can work with categorical data directly WITHOUT requiring one-hot encoding?
1. Logistic Regression
2. Neural Networks
3. Decision Trees
4. Linear Regression

### Q 2(e)
In analog to digital conversion, quantization using 8-bit resolution provides:
1. 128 levels
2. 256 levels
3. 512 levels
4. 1024 levels

### Q 2(f)
Integer encoding for categorical variables can negatively impact performance because:
1. It increases memory usage
2. It implies a false ordering relationship
3. It cannot handle missing values
4. It reduces computational speed

### Q 2(g)
When should outliers be removed from a dataset?
1. Always, before any analysis
2. Only when they are due to errors (sensor malfunction, data entry issues)
3. Never, they contain important information
4. Only when the dataset is large

### Q 2(h)
Which type of missing data has NO pattern to the missingness?
1. Missing at Random (MAR)
2. Not Missing at Random (NMAR)
3. Missing Completely at Random (MCAR)
4. Structured Missing Data (SMD)

### Q 2(i)
The Bag-of-Words representation for text:
1. Preserves the order of words in a document
2. Ignores word order and keeps only frequency counts
3. Uses only the first word of each sentence
4. Requires pre-trained word embeddings

### Q 2(j)
TF-IDF weighting assigns higher weights to:
1. Common words that appear in all documents
2. Rare words that are informative
3. Stop words like "the" and "of"
4. The longest words in the document

---

## SECTION C: Feature Engineering (Questions 19-28)

### Q 3(a)
What is the key difference between feature extraction and feature selection?
1. Feature extraction is faster than selection
2. Feature extraction creates NEW features while selection keeps ORIGINAL features
3. Feature selection requires more memory
4. Feature extraction only works on images

### Q 3(b)
Which statement about Principal Component Analysis (PCA) is TRUE?
1. PCA maintains the physical meaning of original features
2. PCA is a feature selection technique
3. PCA projects features into a lower dimensional space
4. PCA requires labelled data

### Q 3(c)
The curse of dimensionality refers to:
1. High computational cost of algorithms
2. Sparse sampling in high dimensional spaces making modelling difficult
3. The difficulty of visualizing high dimensional data
4. Memory overflow errors

### Q 3(d)
Which of the following is NOT a feature selection method?
1. Wrapper methods
2. Filter methods
3. Embedded methods
4. PCA methods

### Q 3(e)
K-means clustering requires which of the following to be specified IN ADVANCE?
1. The cluster centroids
2. The number of clusters k
3. The class labels
4. The distance threshold

### Q 3(f)
K-means clustering uses which distance metric by default?
1. Manhattan distance
2. Hamming distance
3. Euclidean distance
4. Cosine similarity

### Q 3(g)
K-means clustering can get stuck in local minima. The recommended solution is:
1. Increase the number of clusters
2. Use a smaller dataset
3. Run multiple times with different initial centroids
4. Switch to supervised learning

### Q 3(h)
Which statement about clustering is TRUE?
1. Clustering is a supervised learning technique
2. Clustering requires class labels for training
3. Clustering is unsupervised and finds structure without labels
4. Clustering always produces optimal groupings

### Q 3(i)
In the context of clustering, what does "monothetic" mean?
1. Using multiple characteristics for clustering
2. Using a single characteristic for clustering
3. Having soft cluster boundaries
4. Using hierarchical clustering

### Q 3(j)
Data preparation should be performed:
1. After feature extraction
2. Before feature extraction/selection
3. Only on test data
4. Only when accuracy is low

---

## SECTION D: kNN and Similarity Methods (Questions 29-36)

### Q 4(a)
k-Nearest Neighbours (kNN) is classified as:
1. A parametric algorithm
2. An instance-based (lazy) learning algorithm
3. A model-based algorithm
4. A generative model

### Q 4(b)
In kNN, when k equals the total number of training examples, the classifier:
1. Achieves perfect accuracy
2. Predicts the majority class for all inputs
3. Has maximum variance
4. Cannot make predictions

### Q 4(c)
Which distance metric is appropriate for categorical features in kNN?
1. Euclidean distance
2. Manhattan distance
3. Hamming distance
4. Minkowski distance

### Q 4(d)
Increasing k in kNN typically:
1. Increases variance and decreases bias
2. Decreases variance and increases bias
3. Increases both bias and variance
4. Has no effect on bias-variance

### Q 4(e)
Which of the following is a critical requirement for kNN?
1. Large number of features
2. Feature scaling/normalization
3. Balanced class distribution
4. High-dimensional data

### Q 4(f)
The computational cost of kNN at prediction time is:
1. O(1) - constant
2. O(log n) - logarithmic
3. O(n) - linear in training examples
4. O(n^2) - quadratic

### Q 4(g)
Which statement about kNN is FALSE?
1. kNN has no explicit training phase
2. kNN stores all training data
3. kNN assumes a linear decision boundary
4. kNN is sensitive to irrelevant features

### Q 4(h)
For Minkowski distance, when p=1, the distance is called:
1. Euclidean distance
2. Manhattan distance
3. Chebyshev distance
4. Hamming distance

---

## SECTION E: Model Evaluation (Questions 37-44)

### Q 5(a)
The formula for Recall (Sensitivity) is:
1. TP / (TP + FP)
2. TP / (TP + FN)
3. TN / (TN + FP)
4. (TP + TN) / Total

### Q 5(b)
Accuracy is NOT a reliable metric when:
1. The dataset is large
2. The classes are imbalanced
3. There are many features
4. The model is complex

### Q 5(c)
Which statement about Precision and Specificity is TRUE?
1. They are the same metric
2. They use different components of the confusion matrix
3. Both measure the same thing for positive class
4. Specificity is always greater than Precision

### Q 5(d)
The ROC curve plots:
1. Precision vs Recall
2. True Positive Rate vs False Positive Rate
3. Accuracy vs Error Rate
4. Sensitivity vs Specificity

### Q 5(e)
Overfitting is characterized by:
1. High training error and high test error
2. Low training error and high test error
3. Low training error and low test error
4. High training error and low test error

### Q 5(f)
Which regression metric is MOST sensitive to outliers?
1. Mean Absolute Error (MAE)
2. Median Absolute Deviation (MAD)
3. Mean Squared Error (MSE)
4. Correlation coefficient

### Q 5(g)
The correct formula for classification error is:
1. (TP + TN) / (TP + TN + FP + FN)
2. (FP + FN) / (TP + TN + FP + FN)
3. (FP + FN) / (TP + TN)
4. (TP + TN) / (FP + FN)

### Q 5(h)
High bias in a model typically leads to:
1. Overfitting
2. Underfitting
3. Perfect generalization
4. High variance

---

## SECTION F: Ensemble Methods (Questions 45-48)

### Q 6(a)
Bagging (Bootstrap Aggregating) primarily aims to reduce:
1. Bias
2. Variance
3. Both bias and variance equally
4. Training time

### Q 6(b)
Which statement about Boosting is TRUE?
1. Models are trained in parallel
2. Models are trained sequentially, focusing on previous errors
3. All models have equal weight
4. Boosting only works for regression

### Q 6(c)
Bootstrap sampling involves:
1. Sampling without replacement
2. Sampling with replacement
3. Removing outliers
4. Stratified sampling

### Q 6(d)
According to Condorcet's Jury Theorem, adding more classifiers to an ensemble:
1. Always improves performance
2. Improves performance only if each classifier is better than random (p > 0.5)
3. Always decreases performance
4. Has no effect on performance

---

## SECTION G: Recommender Systems (Questions 49-50)

### Q 7(a)
Collaborative Filtering recommends items based on:
1. Item metadata and content features
2. Behavior and preferences of similar users
3. Random sampling
4. Expert rules

### Q 7(b)
Which similarity measure is appropriate for binary user-item interaction data?
1. Pearson correlation
2. Cosine similarity
3. Jaccard similarity
4. Euclidean distance

---

## END OF EXAMINATION

---

**Note:** Mark your answers clearly. Ensure you have attempted all questions you are confident about before attempting uncertain ones due to negative marking.
