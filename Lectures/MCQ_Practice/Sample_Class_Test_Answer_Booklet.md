# Sample Class Test - Answer Booklet with Explanations

---

## Q 1(a) - Support Vector Machines (SVMs)
**Correct Answer: 3**

> Kernels are used to implicitly map the feature space into a high dimensional space, when extending SVMs to deal with data that cannot be separated well in the original space.

### Explanation:
- **Option 1 is INCORRECT:** SVM does NOT learn any random separation. It specifically finds the maximum margin hyperplane - the decision boundary that maximizes the distance to the nearest training points (support vectors). This is deterministic, not based on chance.

- **Option 2 is INCORRECT:** Slack variables are introduced to handle SOFT MARGINS, allowing some misclassification. While this does help with generalization (which could indirectly help with overfitting), the primary purpose is to handle non-linearly separable data, not specifically to counteract overfitting.

- **Option 3 is CORRECT:** The kernel trick allows SVMs to operate in high-dimensional feature spaces without explicitly computing coordinates in that space. This enables SVMs to find non-linear decision boundaries in the original space by finding linear boundaries in the transformed higher-dimensional space.

- **Option 4 is INCORRECT:** SVMs are trained using quadratic programming (convex optimization), not gradient descent. The optimization problem is convex, guaranteeing a global optimum.

---

## Q 1(b) - Precision and Recall
**Correct Answer: 3**

> Accuracy is not always the best effectiveness measure for a classifier.

### Explanation:
- **Option 1 is INCORRECT:** There is typically a TRADE-OFF between precision and recall. Increasing recall often DECREASES precision (not increases). When you try to catch more positives, you often include more false positives.

- **Option 2 is INCORRECT:** The statement uses "always" which makes it false. While there is generally a trade-off, it's not a strict mathematical rule that precision increase ALWAYS causes recall decrease.

- **Option 3 is CORRECT:** For imbalanced datasets, accuracy can be misleading. For example, if only 1% of patients have a disease, predicting "no disease" for everyone gives 99% accuracy but is useless. In such cases, precision, recall, F1-score, or AUC-ROC are more appropriate.

- **Option 4 is INCORRECT:** Good training accuracy does NOT guarantee good test accuracy. This is the classic definition of overfitting - when a model performs well on training data but poorly on unseen test data.

---

## Q 1(c) - Logistic Regression
**Correct Answer: 3**

> Logistic regression uses logarithmic functions for predicting continuous valued outputs.

### Explanation:
- **Option 1 is TRUE:** Logistic regression can handle multi-class classification using one-vs-all (also called one-vs-rest) approach, where separate binary classifiers are trained for each class.

- **Option 2 is TRUE:** Basic logistic regression produces linear decision boundaries in the feature space. (Non-linear boundaries require feature transformation or polynomial features.)

- **Option 3 is FALSE (CORRECT ANSWER):** Logistic regression does NOT predict continuous outputs. It uses the sigmoid (logistic) function to produce PROBABILITY outputs between 0 and 1 for CLASSIFICATION tasks. The logarithm appears in the log-odds (logit) transformation, but the output is a probability for classification, not a continuous prediction.

- **Option 4 is TRUE:** The sigmoid function outputs values between 0 and 1, which can be interpreted as the probability of belonging to the positive class.

---

## Q 1(d) - kNN Tunable Parameter
**Correct Answer: 3**

> Number of nearest neighbours

### Explanation:
- **Option 1 is INCORRECT:** Regression order of a polynomial is relevant for polynomial regression, not kNN.

- **Option 2 is INCORRECT:** Number of nodes in a data structure is not a learning parameter - it might relate to implementation (like KD-trees for speedup) but not to the learning algorithm itself.

- **Option 3 is CORRECT:** The value of k (number of nearest neighbours) is the primary hyperparameter in kNN. Small k leads to overfitting (high variance, low bias), while large k leads to underfitting (low variance, high bias). Choosing the right k through validation is key to good performance.

- **Option 4 is INCORRECT:** Kernel type is relevant for SVMs and kernel methods, not standard kNN (though kernel-weighted kNN exists, it's not the primary tunable element).

---

## Q 1(e) - Distance Metrics for kNN with Continuous Features
**Correct Answer: 1**

> Euclidean Distance

### Explanation:
- **Option 1 is CORRECT:** Euclidean distance is the most commonly used and most appropriate distance metric for continuous numerical features. It measures the straight-line distance between points in feature space.

- **Option 2 is INCORRECT:** Hamming distance counts the number of positions where corresponding values differ. It is designed for CATEGORICAL or BINARY features, not continuous features.

- **Option 3 is PARTIALLY CORRECT but not MOST appropriate:** Manhattan distance (L1 norm) can be used for continuous features, but Euclidean distance is more commonly used and often preferred as it accounts for diagonal distances. The question asks for "most appropriate."

- **Option 4 is INCORRECT:** Minkowski 0-norm is not a valid distance metric (the 0-norm counts non-zero elements). Standard norms are p >= 1.

---

## Q 1(f) - Training Algorithm for Neural Networks
**Correct Answer: 1**

> Gradient Descent

### Explanation:
- **Option 1 is CORRECT:** Gradient descent (and its variants like stochastic gradient descent, Adam, etc.) is the standard algorithm for training neural networks. It iteratively adjusts weights to minimize the loss function by following the negative gradient.

- **Option 2 is INCORRECT:** Greedy optimization makes locally optimal choices but is not the standard approach for neural network training.

- **Option 3 is INCORRECT:** Shortest path algorithms (like Dijkstra's) are for graph problems, not neural network training.

- **Option 4 is INCORRECT:** While Bayesian methods exist for neural networks (Bayesian Neural Networks), they are not the "common" training algorithm.

- **Option 5 is INCORRECT:** ID3 is a decision tree learning algorithm, not used for neural networks.

---

## Q 1(g) - Classification Error Formula
**Correct Answer: 1**

> (FP + FN) / (TP + TN + FP + FN)

### Explanation:
Classification Error = 1 - Accuracy = (Total Mistakes) / (Total Predictions)

- **Option 1 is CORRECT:** (FP + FN) / (TP + TN + FP + FN) = (False Positives + False Negatives) / Total = Classification Error. This counts all wrong predictions divided by all predictions.

- **Option 2 is INCORRECT:** (FP + TP) / Total does not represent error - it's the total positive predictions rate (predicted positive rate).

- **Option 3 is INCORRECT:** (FP + FN) / (TP + TN) divides errors by correct predictions only, which is not the standard error formula.

- **Option 4 is INCORRECT:** (TP + TN) / (TP + TN + FP + FN) = Accuracy, not error.

---

## Q 1(h) - Neural Networks Properties
**Correct Answer: 2**

> Can represent any bounded continuous function

### Explanation:
- **Option 1 is INCORRECT:** Neural networks CAN and OFTEN DO overfit, especially when they have many parameters relative to training data. Regularization techniques (dropout, L2, etc.) are used specifically to combat overfitting.

- **Option 2 is CORRECT:** This is the Universal Approximation Theorem. A feedforward neural network with a single hidden layer containing a finite number of neurons can approximate any bounded continuous function to arbitrary precision (given enough neurons).

- **Option 3 is INCORRECT:** No single algorithm is always the best for every problem (No Free Lunch Theorem). Neural networks excel at certain tasks but may be outperformed by other methods for specific problems.

- **Option 4 is INCORRECT:** Neural networks are often considered "black boxes" and are generally NOT interpretable. Their decision-making process is difficult to explain compared to models like decision trees.

---

## Q 1(i) - Cross-Validation for Wearable Sensor Data
**Correct Answer: 2**

> Leave one-subject out cross validation

### Explanation:
- **Option 1 is INCORRECT:** Leave-one-trial-out doesn't account for subject-specific patterns. Multiple trials from the same subject would appear in both training and test, leading to overly optimistic results.

- **Option 2 is CORRECT:** Leave-one-subject-out (LOSO) is the gold standard for human activity recognition with multiple subjects. Since the goal is to generalize to NEW users, you must ensure no data from the test subject appears in training. This gives the most realistic estimate of real-world performance.

- **Option 3 is INCORRECT:** Standard 10-fold cross-validation would randomly split data, mixing trials from the same subject between training and test. This causes data leakage and overestimates performance.

- **Option 4 is INCORRECT:** Random 80:10:10 split suffers from the same problem - subject data would leak between splits.

---

## Q 1(j) - Decision Trees Properties
**Correct Answer: 1**

> Decision Trees are difficult for humans to interpret

### Explanation:
- **Option 1 is FALSE (CORRECT ANSWER):** Decision trees are actually one of the MOST interpretable models. They can be visualized as flowcharts with clear if-then rules. This is a major advantage of decision trees over "black box" models like neural networks.

- **Option 2 is TRUE:** Decision trees can handle missing data through various strategies (surrogate splits, treating missing as a separate category).

- **Option 3 is TRUE:** At test time, prediction follows a path from root to leaf, which takes O(depth of tree) comparisons - very fast.

- **Option 4 is TRUE:** Irrelevant attributes are naturally handled because they won't be selected for splits if they don't provide information gain.

---

## Summary Table

| Question | Correct Answer | Topic |
|----------|---------------|-------|
| Q 1(a) | 3 | Support Vector Machines |
| Q 1(b) | 3 | Precision/Recall/Accuracy |
| Q 1(c) | 3 | Logistic Regression |
| Q 1(d) | 3 | kNN Parameters |
| Q 1(e) | 1 | Distance Metrics |
| Q 1(f) | 1 | Neural Network Training |
| Q 1(g) | 1 | Classification Error |
| Q 1(h) | 2 | Neural Network Properties |
| Q 1(i) | 2 | Cross-Validation |
| Q 1(j) | 1 | Decision Trees |

---

## Key Takeaways for MCQs

1. **Watch for absolute statements** - Words like "always", "never", "only" often indicate incorrect options.

2. **Know the trade-offs** - Precision vs Recall, Bias vs Variance, Training error vs Test error.

3. **Understand metric limitations** - Accuracy fails for imbalanced data.

4. **Know algorithm characteristics** - SVM uses quadratic programming (not gradient descent), kNN is lazy/non-parametric.

5. **Validation strategy matters** - For subject-based data, use leave-one-subject-out.

---

*Good luck with your exam!*
