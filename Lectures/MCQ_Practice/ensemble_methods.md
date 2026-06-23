==================================================
ENSEMBLE METHODS
==================================================

KEY IDEA
Combine multiple models to produce a stronger model than any individual model.

Weak learners + aggregation → strong learner

Wisdom of crowds principle:
If each classifier has probability p > 0.5 of being correct,
then increasing number of classifiers → accuracy → 1

But:
If p < 0.5 → MORE models make performance WORSE
(Condorcet Jury Theorem)

--------------------------------------------------
BIAS vs VARIANCE PURPOSE OF ENSEMBLES
--------------------------------------------------

High variance models → reduce variance → BAGGING
High bias models → reduce bias → BOOSTING / STACKING

--------------------------------------------------
TYPES OF ENSEMBLES
--------------------------------------------------

1) BAGGING (Bootstrap Aggregating)
- Parallel training
- Independent models
- Uses bootstrap sampling (sampling with replacement)
- Combine using averaging / majority vote
- Mainly reduces variance
- Typical example: Random Forest

2) BOOSTING
- Sequential training
- Each model depends on previous errors
- Focuses on misclassified examples
- Reduces bias (and variance sometimes)
- Examples: AdaBoost, Gradient Boosting, XGBoost

3) STACKING
- Different types of models (heterogeneous)
- Meta-model learns how to combine predictions
- Parallel base models → trained combiner model

--------------------------------------------------
OUTPUT COMBINATION
--------------------------------------------------

Regression:
Average predictions

Classification:
Majority voting OR weighted voting

--------------------------------------------------
BOOTSTRAPPING
--------------------------------------------------

Create multiple datasets by sampling WITH replacement
Models trained on bootstrap datasets approximate independence

Averaging independent estimators:
Mean stays same
Variance decreases

--------------------------------------------------
NEGATIVE MARKING MCQ TRAPS
--------------------------------------------------

1) Bagging does NOT reduce bias (mainly variance reduction)
2) Boosting is NOT parallel (sequential learning)
3) More classifiers is NOT always better (only if p > 0.5)
4) Bootstrap sampling uses replacement (students often say without)
5) Random Forest = bagging + feature randomness (random subspace)
6) Stacking trains a meta-learner (not voting)
7) Averaging reduces variance but NOT expected value
