from fpdf import FPDF

class ExamPDF(FPDF):
    def __init__(self):
        super().__init__()
        self.add_font('DejaVu', '', 'C:/Windows/Fonts/arial.ttf')
        self.add_font('DejaVu', 'B', 'C:/Windows/Fonts/arialbd.ttf')
        self.add_font('DejaVu', 'I', 'C:/Windows/Fonts/ariali.ttf')

    def header(self):
        pass

    def footer(self):
        self.set_y(-15)
        self.set_font('DejaVu', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', align='C')

    def chapter_title(self, title, size=16):
        self.set_font('DejaVu', 'B', size)
        self.set_text_color(0, 100, 150)
        self.multi_cell(0, 8, title)
        self.set_text_color(0, 0, 0)
        self.ln(2)

    def section_title(self, title, size=12):
        self.set_font('DejaVu', 'B', size)
        self.set_text_color(0, 80, 120)
        self.multi_cell(0, 7, title)
        self.set_text_color(0, 0, 0)
        self.ln(1)

    def question_number(self, qnum):
        self.set_font('DejaVu', 'B', 11)
        self.set_text_color(0, 128, 128)
        self.cell(0, 6, qnum)
        self.ln()
        self.set_text_color(0, 0, 0)

    def question_text(self, text):
        self.set_font('DejaVu', '', 10)
        self.multi_cell(0, 5, text)
        self.ln(1)

    def option(self, num, text):
        self.set_font('DejaVu', '', 10)
        self.multi_cell(0, 5, f"   {num}. {text}")

    def body_text(self, text, bold=False):
        if bold:
            self.set_font('DejaVu', 'B', 10)
        else:
            self.set_font('DejaVu', '', 10)
        self.multi_cell(0, 5, text)
        self.ln(1)

    def horizontal_line(self):
        self.ln(2)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(4)

def create_exam_pdf():
    pdf = ExamPDF()
    pdf.add_page()

    # Title
    pdf.chapter_title("Advanced Machine Learning - MCQ Examination", 18)
    pdf.ln(3)

    # Info box
    pdf.set_font('DejaVu', 'B', 10)
    info_lines = [
        "Total Questions: 50",
        "Total Marks: 100 (2 marks per question)",
        "Negative Marking: -0.5 marks for each wrong answer",
        "Duration: 90 minutes"
    ]
    for line in info_lines:
        pdf.cell(0, 6, line)
        pdf.ln()

    pdf.horizontal_line()

    # Instructions
    pdf.section_title("Instructions")
    instructions = [
        "- Each question has ONE correct answer",
        "- Wrong answers attract negative marking (-0.5)",
        "- Unanswered questions carry no penalty",
        "- Read each question carefully before answering"
    ]
    pdf.set_font('DejaVu', '', 10)
    for inst in instructions:
        pdf.cell(0, 5, inst)
        pdf.ln()

    pdf.horizontal_line()

    # SECTION A
    pdf.section_title("SECTION A: Machine Learning Foundations (Questions 1-8)", 12)
    pdf.ln(2)

    questions_a = [
        ("Q 1(a)", "According to Mitchell's formal definition, a program is said to learn if:",
         ["It can memorize all training examples perfectly",
          "Its performance at a task improves with experience",
          "It can execute faster with more data",
          "It produces outputs without any input data"]),
        ("Q 1(b)", "Which of the following is NOT a component of a machine learning system?",
         ["Data", "Cost function", "Optimization algorithm", "Rule-based expert system"]),
        ("Q 1(c)", "In machine learning, regression tasks involve:",
         ["Predicting discrete class labels",
          "Predicting continuous valued outputs",
          "Grouping similar data points together",
          "Finding the shortest path between nodes"]),
        ("Q 1(d)", "Which of the following is an example of an unsupervised learning task?",
         ["Spam detection", "House price prediction",
          "Customer segmentation through clustering", "Medical diagnosis classification"]),
        ("Q 1(e)", "In the context of ML, features are:",
         ["The output labels we want to predict",
          "The input attributes representing data points",
          "The parameters of the model",
          "The evaluation metrics"]),
        ("Q 1(f)", "Which statement about machine learning is FALSE?",
         ["ML solves problems difficult to hard-code rules for",
          "ML programs behaviour directly",
          "ML learns patterns from data",
          "Feature representation affects algorithm success"]),
        ("Q 1(g)", "A retrieval task in machine learning is best described as:",
         ["Predicting the class of a new instance",
          "Finding similar items to a query",
          "Estimating a continuous value",
          "Assigning cluster labels to data"]),
        ("Q 1(h)", "The performance measure P in Mitchell's definition is essential because:",
         ["It determines the type of model to use",
          "It defines what improvement means for learning",
          "It specifies the data collection method",
          "It controls the optimization algorithm"]),
    ]

    for qnum, qtext, options in questions_a:
        pdf.question_number(qnum)
        pdf.question_text(qtext)
        for i, opt in enumerate(options, 1):
            pdf.option(i, opt)
        pdf.ln(3)

    # SECTION B
    pdf.add_page()
    pdf.section_title("SECTION B: Data Representation (Questions 9-18)", 12)
    pdf.ln(2)

    questions_b = [
        ("Q 2(a)", "Which type of attribute has a natural ordering but should NOT have arithmetic operations performed on it?",
         ["Categorical", "Ordinal", "Numeric", "Binary"]),
        ("Q 2(b)", "The correct formula for Z-score normalization is:",
         ["x' = (x - min) / (max - min)", "x' = (x - mean) / std_dev",
          "x' = x / max", "x' = (x - median) / IQR"]),
        ("Q 2(c)", "One-hot encoding is most appropriate for:",
         ["Ordinal attributes", "Categorical attributes", "Numeric attributes", "Continuous attributes"]),
        ("Q 2(d)", "Which ML algorithm can work with categorical data directly WITHOUT requiring one-hot encoding?",
         ["Logistic Regression", "Neural Networks", "Decision Trees", "Linear Regression"]),
        ("Q 2(e)", "In analog to digital conversion, quantization using 8-bit resolution provides:",
         ["128 levels", "256 levels", "512 levels", "1024 levels"]),
        ("Q 2(f)", "Integer encoding for categorical variables can negatively impact performance because:",
         ["It increases memory usage", "It implies a false ordering relationship",
          "It cannot handle missing values", "It reduces computational speed"]),
        ("Q 2(g)", "When should outliers be removed from a dataset?",
         ["Always, before any analysis",
          "Only when they are due to errors (sensor malfunction, data entry issues)",
          "Never, they contain important information",
          "Only when the dataset is large"]),
        ("Q 2(h)", "Which type of missing data has NO pattern to the missingness?",
         ["Missing at Random (MAR)", "Not Missing at Random (NMAR)",
          "Missing Completely at Random (MCAR)", "Structured Missing Data (SMD)"]),
        ("Q 2(i)", "The Bag-of-Words representation for text:",
         ["Preserves the order of words in a document",
          "Ignores word order and keeps only frequency counts",
          "Uses only the first word of each sentence",
          "Requires pre-trained word embeddings"]),
        ("Q 2(j)", "TF-IDF weighting assigns higher weights to:",
         ["Common words that appear in all documents",
          "Rare words that are informative",
          "Stop words like 'the' and 'of'",
          "The longest words in the document"]),
    ]

    for qnum, qtext, options in questions_b:
        pdf.question_number(qnum)
        pdf.question_text(qtext)
        for i, opt in enumerate(options, 1):
            pdf.option(i, opt)
        pdf.ln(3)

    # SECTION C
    pdf.add_page()
    pdf.section_title("SECTION C: Feature Engineering (Questions 19-28)", 12)
    pdf.ln(2)

    questions_c = [
        ("Q 3(a)", "What is the key difference between feature extraction and feature selection?",
         ["Feature extraction is faster than selection",
          "Feature extraction creates NEW features while selection keeps ORIGINAL features",
          "Feature selection requires more memory",
          "Feature extraction only works on images"]),
        ("Q 3(b)", "Which statement about Principal Component Analysis (PCA) is TRUE?",
         ["PCA maintains the physical meaning of original features",
          "PCA is a feature selection technique",
          "PCA projects features into a lower dimensional space",
          "PCA requires labelled data"]),
        ("Q 3(c)", "The curse of dimensionality refers to:",
         ["High computational cost of algorithms",
          "Sparse sampling in high dimensional spaces making modelling difficult",
          "The difficulty of visualizing high dimensional data",
          "Memory overflow errors"]),
        ("Q 3(d)", "Which of the following is NOT a feature selection method?",
         ["Wrapper methods", "Filter methods", "Embedded methods", "PCA methods"]),
        ("Q 3(e)", "K-means clustering requires which of the following to be specified IN ADVANCE?",
         ["The cluster centroids", "The number of clusters k",
          "The class labels", "The distance threshold"]),
        ("Q 3(f)", "K-means clustering uses which distance metric by default?",
         ["Manhattan distance", "Hamming distance", "Euclidean distance", "Cosine similarity"]),
        ("Q 3(g)", "K-means clustering can get stuck in local minima. The recommended solution is:",
         ["Increase the number of clusters", "Use a smaller dataset",
          "Run multiple times with different initial centroids",
          "Switch to supervised learning"]),
        ("Q 3(h)", "Which statement about clustering is TRUE?",
         ["Clustering is a supervised learning technique",
          "Clustering requires class labels for training",
          "Clustering is unsupervised and finds structure without labels",
          "Clustering always produces optimal groupings"]),
        ("Q 3(i)", "In the context of clustering, what does 'monothetic' mean?",
         ["Using multiple characteristics for clustering",
          "Using a single characteristic for clustering",
          "Having soft cluster boundaries",
          "Using hierarchical clustering"]),
        ("Q 3(j)", "Data preparation should be performed:",
         ["After feature extraction", "Before feature extraction/selection",
          "Only on test data", "Only when accuracy is low"]),
    ]

    for qnum, qtext, options in questions_c:
        pdf.question_number(qnum)
        pdf.question_text(qtext)
        for i, opt in enumerate(options, 1):
            pdf.option(i, opt)
        pdf.ln(3)

    # SECTION D
    pdf.add_page()
    pdf.section_title("SECTION D: kNN and Similarity Methods (Questions 29-36)", 12)
    pdf.ln(2)

    questions_d = [
        ("Q 4(a)", "k-Nearest Neighbours (kNN) is classified as:",
         ["A parametric algorithm", "An instance-based (lazy) learning algorithm",
          "A model-based algorithm", "A generative model"]),
        ("Q 4(b)", "In kNN, when k equals the total number of training examples, the classifier:",
         ["Achieves perfect accuracy", "Predicts the majority class for all inputs",
          "Has maximum variance", "Cannot make predictions"]),
        ("Q 4(c)", "Which distance metric is appropriate for categorical features in kNN?",
         ["Euclidean distance", "Manhattan distance", "Hamming distance", "Minkowski distance"]),
        ("Q 4(d)", "Increasing k in kNN typically:",
         ["Increases variance and decreases bias",
          "Decreases variance and increases bias",
          "Increases both bias and variance",
          "Has no effect on bias-variance"]),
        ("Q 4(e)", "Which of the following is a critical requirement for kNN?",
         ["Large number of features", "Feature scaling/normalization",
          "Balanced class distribution", "High-dimensional data"]),
        ("Q 4(f)", "The computational cost of kNN at prediction time is:",
         ["O(1) - constant", "O(log n) - logarithmic",
          "O(n) - linear in training examples", "O(n^2) - quadratic"]),
        ("Q 4(g)", "Which statement about kNN is FALSE?",
         ["kNN has no explicit training phase", "kNN stores all training data",
          "kNN assumes a linear decision boundary", "kNN is sensitive to irrelevant features"]),
        ("Q 4(h)", "For Minkowski distance, when p=1, the distance is called:",
         ["Euclidean distance", "Manhattan distance", "Chebyshev distance", "Hamming distance"]),
    ]

    for qnum, qtext, options in questions_d:
        pdf.question_number(qnum)
        pdf.question_text(qtext)
        for i, opt in enumerate(options, 1):
            pdf.option(i, opt)
        pdf.ln(3)

    # SECTION E
    pdf.add_page()
    pdf.section_title("SECTION E: Model Evaluation (Questions 37-44)", 12)
    pdf.ln(2)

    questions_e = [
        ("Q 5(a)", "The formula for Recall (Sensitivity) is:",
         ["TP / (TP + FP)", "TP / (TP + FN)", "TN / (TN + FP)", "(TP + TN) / Total"]),
        ("Q 5(b)", "Accuracy is NOT a reliable metric when:",
         ["The dataset is large", "The classes are imbalanced",
          "There are many features", "The model is complex"]),
        ("Q 5(c)", "Which statement about Precision and Specificity is TRUE?",
         ["They are the same metric",
          "They use different components of the confusion matrix",
          "Both measure the same thing for positive class",
          "Specificity is always greater than Precision"]),
        ("Q 5(d)", "The ROC curve plots:",
         ["Precision vs Recall", "True Positive Rate vs False Positive Rate",
          "Accuracy vs Error Rate", "Sensitivity vs Specificity"]),
        ("Q 5(e)", "Overfitting is characterized by:",
         ["High training error and high test error",
          "Low training error and high test error",
          "Low training error and low test error",
          "High training error and low test error"]),
        ("Q 5(f)", "Which regression metric is MOST sensitive to outliers?",
         ["Mean Absolute Error (MAE)", "Median Absolute Deviation (MAD)",
          "Mean Squared Error (MSE)", "Correlation coefficient"]),
        ("Q 5(g)", "The correct formula for classification error is:",
         ["(TP + TN) / (TP + TN + FP + FN)",
          "(FP + FN) / (TP + TN + FP + FN)",
          "(FP + FN) / (TP + TN)",
          "(TP + TN) / (FP + FN)"]),
        ("Q 5(h)", "High bias in a model typically leads to:",
         ["Overfitting", "Underfitting", "Perfect generalization", "High variance"]),
    ]

    for qnum, qtext, options in questions_e:
        pdf.question_number(qnum)
        pdf.question_text(qtext)
        for i, opt in enumerate(options, 1):
            pdf.option(i, opt)
        pdf.ln(3)

    # SECTION F
    pdf.add_page()
    pdf.section_title("SECTION F: Ensemble Methods (Questions 45-48)", 12)
    pdf.ln(2)

    questions_f = [
        ("Q 6(a)", "Bagging (Bootstrap Aggregating) primarily aims to reduce:",
         ["Bias", "Variance", "Both bias and variance equally", "Training time"]),
        ("Q 6(b)", "Which statement about Boosting is TRUE?",
         ["Models are trained in parallel",
          "Models are trained sequentially, focusing on previous errors",
          "All models have equal weight",
          "Boosting only works for regression"]),
        ("Q 6(c)", "Bootstrap sampling involves:",
         ["Sampling without replacement", "Sampling with replacement",
          "Removing outliers", "Stratified sampling"]),
        ("Q 6(d)", "According to Condorcet's Jury Theorem, adding more classifiers to an ensemble:",
         ["Always improves performance",
          "Improves performance only if each classifier is better than random (p > 0.5)",
          "Always decreases performance",
          "Has no effect on performance"]),
    ]

    for qnum, qtext, options in questions_f:
        pdf.question_number(qnum)
        pdf.question_text(qtext)
        for i, opt in enumerate(options, 1):
            pdf.option(i, opt)
        pdf.ln(3)

    # SECTION G
    pdf.section_title("SECTION G: Recommender Systems (Questions 49-50)", 12)
    pdf.ln(2)

    questions_g = [
        ("Q 7(a)", "Collaborative Filtering recommends items based on:",
         ["Item metadata and content features",
          "Behavior and preferences of similar users",
          "Random sampling",
          "Expert rules"]),
        ("Q 7(b)", "Which similarity measure is appropriate for binary user-item interaction data?",
         ["Pearson correlation", "Cosine similarity",
          "Jaccard similarity", "Euclidean distance"]),
    ]

    for qnum, qtext, options in questions_g:
        pdf.question_number(qnum)
        pdf.question_text(qtext)
        for i, opt in enumerate(options, 1):
            pdf.option(i, opt)
        pdf.ln(3)

    pdf.horizontal_line()
    pdf.chapter_title("END OF EXAMINATION", 14)
    pdf.body_text("Note: Mark your answers clearly. Ensure you have attempted all questions you are confident about before attempting uncertain ones due to negative marking.")

    pdf.output("D:/Final Year/Advanced ML/Lectures/MCQ_Practice/Advanced_ML_50Q_MCQ_Exam.pdf")
    print("Created: Advanced_ML_50Q_MCQ_Exam.pdf")


def create_answer_key_pdf():
    pdf = ExamPDF()
    pdf.add_page()

    # Title
    pdf.chapter_title("Advanced ML 50-Question MCQ - Answer Key", 16)
    pdf.body_text("Marking Scheme: +2 for correct, -0.5 for incorrect, 0 for unanswered", bold=True)
    pdf.horizontal_line()

    # Quick Reference Table
    pdf.section_title("Quick Reference Answer Table")
    pdf.set_font('DejaVu', 'B', 9)

    headers = ["Sec A", "Sec B", "Sec C", "Sec D", "Sec E/F/G"]
    for h in headers:
        pdf.cell(36, 6, h, border=1, align='C')
    pdf.ln()

    pdf.set_font('DejaVu', '', 9)
    answers = [
        ["1(a): 2", "2(a): 2", "3(a): 2", "4(a): 2", "5(a): 2"],
        ["1(b): 4", "2(b): 2", "3(b): 3", "4(b): 2", "5(b): 2"],
        ["1(c): 2", "2(c): 2", "3(c): 2", "4(c): 3", "5(c): 2"],
        ["1(d): 3", "2(d): 3", "3(d): 4", "4(d): 2", "5(d): 2"],
        ["1(e): 2", "2(e): 2", "3(e): 2", "4(e): 2", "5(e): 2"],
        ["1(f): 2", "2(f): 2", "3(f): 3", "4(f): 3", "5(f): 3"],
        ["1(g): 2", "2(g): 2", "3(g): 3", "4(g): 3", "5(g): 2"],
        ["1(h): 2", "2(h): 3", "3(h): 3", "4(h): 2", "5(h): 2"],
        ["", "2(i): 2", "3(i): 2", "", "6(a): 2"],
        ["", "2(j): 2", "3(j): 2", "", "6(b): 2"],
        ["", "", "", "", "6(c): 2"],
        ["", "", "", "", "6(d): 2"],
        ["", "", "", "", "7(a): 2"],
        ["", "", "", "", "7(b): 3"],
    ]

    for row in answers:
        for cell in row:
            pdf.cell(36, 5, cell, border=1, align='C')
        pdf.ln()

    pdf.horizontal_line()

    # Section A Explanations
    pdf.add_page()
    pdf.section_title("SECTION A: Machine Learning Foundations - Explanations")

    explanations_a = [
        ("Q 1(a) - Answer: 2", "Its performance at a task improves with experience",
         "Mitchell's definition: A program learns from Experience E with respect to Task T and Performance measure P if performance improves with E. Learning is NOT memorization."),
        ("Q 1(b) - Answer: 4", "Rule-based expert system",
         "The four components of ML are: Data, Model, Cost function, and Optimization algorithm. Rule-based systems do NOT learn from data."),
        ("Q 1(c) - Answer: 2", "Predicting continuous valued outputs",
         "Regression predicts continuous values. Classification predicts discrete labels, clustering groups without labels."),
        ("Q 1(d) - Answer: 3", "Customer segmentation through clustering",
         "Clustering is unsupervised - NO labels. Spam detection, price prediction, and diagnosis all need labelled data (supervised)."),
        ("Q 1(e) - Answer: 2", "The input attributes representing data points",
         "Features are inputs (x), labels are outputs (y). Each data point is represented as a feature vector."),
        ("Q 1(f) - Answer: 2", "ML programs behaviour directly",
         "FALSE. ML does NOT program behaviour directly - it programs LEARNING. Behaviour emerges from patterns."),
        ("Q 1(g) - Answer: 2", "Finding similar items to a query",
         "Retrieval/similarity = finding items similar to a query (nearest neighbour search), different from classification."),
        ("Q 1(h) - Answer: 2", "It defines what improvement means for learning",
         "Performance measure P quantifies learning. Without P, we cannot determine if improvement occurs."),
    ]

    for qnum, ans, exp in explanations_a:
        pdf.set_font('DejaVu', 'B', 10)
        pdf.set_text_color(0, 100, 100)
        pdf.cell(0, 6, qnum)
        pdf.ln()
        pdf.set_text_color(0, 128, 0)
        pdf.cell(0, 5, ans)
        pdf.ln()
        pdf.set_text_color(0, 0, 0)
        pdf.set_font('DejaVu', '', 9)
        pdf.multi_cell(0, 4, exp)
        pdf.ln(2)

    # Section B Explanations
    pdf.add_page()
    pdf.section_title("SECTION B: Data Representation - Explanations")

    explanations_b = [
        ("Q 2(a) - Answer: 2", "Ordinal", "Ordinal has natural ordering but arithmetic is meaningless. You can compare (<, =, >) but NOT add/multiply."),
        ("Q 2(b) - Answer: 2", "x' = (x - mean) / std_dev", "Z-score transforms to zero mean, unit variance. Min-Max is (x-min)/(max-min) maps to [0,1]."),
        ("Q 2(c) - Answer: 2", "Categorical attributes", "One-hot creates binary variables for each category. For ordinal, use integer encoding."),
        ("Q 2(d) - Answer: 3", "Decision Trees", "Decision Trees make splits based on equality tests, working directly with categories."),
        ("Q 2(e) - Answer: 2", "256 levels", "8-bit = 2^8 = 256 levels. 16-bit = 65,536 levels."),
        ("Q 2(f) - Answer: 2", "It implies a false ordering relationship", "Integer encoding (1,2,3) implies Rock < Jazz < Pop, which is meaningless."),
        ("Q 2(g) - Answer: 2", "Only when due to errors", "Keep genuine outliers. Only remove if caused by errors. Handle BEFORE normalization."),
        ("Q 2(h) - Answer: 3", "Missing Completely at Random (MCAR)", "MCAR = purely random, no pattern. MAR = random within subsample. NMAR = systematic pattern."),
        ("Q 2(i) - Answer: 2", "Ignores word order, keeps frequency counts", "Bag-of-Words = word count vectors, ignoring order and grammar."),
        ("Q 2(j) - Answer: 2", "Rare words that are informative", "TF-IDF upweights rare words, downweights common stopwords."),
    ]

    for qnum, ans, exp in explanations_b:
        pdf.set_font('DejaVu', 'B', 10)
        pdf.set_text_color(0, 100, 100)
        pdf.cell(0, 6, qnum)
        pdf.ln()
        pdf.set_text_color(0, 128, 0)
        pdf.cell(0, 5, ans)
        pdf.ln()
        pdf.set_text_color(0, 0, 0)
        pdf.set_font('DejaVu', '', 9)
        pdf.multi_cell(0, 4, exp)
        pdf.ln(2)

    # Section C Explanations
    pdf.add_page()
    pdf.section_title("SECTION C: Feature Engineering - Explanations")

    explanations_c = [
        ("Q 3(a) - Answer: 2", "Extraction creates NEW, selection keeps ORIGINAL", "Key distinction: Extraction (PCA) creates new features losing physical meaning. Selection picks subset."),
        ("Q 3(b) - Answer: 3", "PCA projects features into lower dimensional space", "PCA is EXTRACTION, creates linear combinations. Reduces dimensionality preserving variance."),
        ("Q 3(c) - Answer: 2", "Sparse sampling in high dimensions", "High dimensions = rapid volume growth = sparse data = difficult modelling."),
        ("Q 3(d) - Answer: 4", "PCA methods", "PCA is EXTRACTION not selection. Selection methods: Wrapper, Filter, Embedded."),
        ("Q 3(e) - Answer: 2", "The number of clusters k", "K-means requires k IN ADVANCE - a key limitation."),
        ("Q 3(f) - Answer: 3", "Euclidean distance", "K-means uses Euclidean distance for centroid assignment."),
        ("Q 3(g) - Answer: 3", "Run multiple times with different initial centroids", "Local minima solution: multiple runs, pick minimum total distance."),
        ("Q 3(h) - Answer: 3", "Clustering is unsupervised", "Clustering is UNSUPERVISED - no labels used, discovers natural groupings."),
        ("Q 3(i) - Answer: 2", "Using a single characteristic", "Monothetic = single characteristic. Polythetic = multiple characteristics."),
        ("Q 3(j) - Answer: 2", "Before feature extraction/selection", "Data preparation (outliers, missing data) comes FIRST."),
    ]

    for qnum, ans, exp in explanations_c:
        pdf.set_font('DejaVu', 'B', 10)
        pdf.set_text_color(0, 100, 100)
        pdf.cell(0, 6, qnum)
        pdf.ln()
        pdf.set_text_color(0, 128, 0)
        pdf.cell(0, 5, ans)
        pdf.ln()
        pdf.set_text_color(0, 0, 0)
        pdf.set_font('DejaVu', '', 9)
        pdf.multi_cell(0, 4, exp)
        pdf.ln(2)

    # Section D Explanations
    pdf.add_page()
    pdf.section_title("SECTION D: kNN and Similarity Methods - Explanations")

    explanations_d = [
        ("Q 4(a) - Answer: 2", "Instance-based (lazy) learning algorithm", "kNN is lazy/instance-based/non-parametric. Stores all data, no explicit model."),
        ("Q 4(b) - Answer: 2", "Predicts majority class for all inputs", "k=N means same neighbours for all inputs = always majority class."),
        ("Q 4(c) - Answer: 3", "Hamming distance", "Hamming counts mismatches - for categorical/binary. Euclidean for continuous only."),
        ("Q 4(d) - Answer: 2", "Decreases variance and increases bias", "Higher k = smoother boundary = lower variance, higher bias."),
        ("Q 4(e) - Answer: 2", "Feature scaling/normalization", "Distance-based algorithm requires same-scale features or large values dominate."),
        ("Q 4(f) - Answer: 3", "O(n) - linear in training examples", "Prediction computes distance to ALL points = O(n). Training is O(1)."),
        ("Q 4(g) - Answer: 3", "kNN assumes a linear decision boundary", "FALSE - kNN creates highly NON-LINEAR boundaries (Voronoi cells)."),
        ("Q 4(h) - Answer: 2", "Manhattan distance", "Minkowski: p=1 Manhattan, p=2 Euclidean, p=inf Chebyshev."),
    ]

    for qnum, ans, exp in explanations_d:
        pdf.set_font('DejaVu', 'B', 10)
        pdf.set_text_color(0, 100, 100)
        pdf.cell(0, 6, qnum)
        pdf.ln()
        pdf.set_text_color(0, 128, 0)
        pdf.cell(0, 5, ans)
        pdf.ln()
        pdf.set_text_color(0, 0, 0)
        pdf.set_font('DejaVu', '', 9)
        pdf.multi_cell(0, 4, exp)
        pdf.ln(2)

    # Section E Explanations
    pdf.add_page()
    pdf.section_title("SECTION E: Model Evaluation - Explanations")

    explanations_e = [
        ("Q 5(a) - Answer: 2", "TP / (TP + FN)", "Recall = TP/(TP+FN) = 'Of actual positives, how many caught?' Also Sensitivity/TPR."),
        ("Q 5(b) - Answer: 2", "The classes are imbalanced", "99% negative: predicting all negative = 99% accuracy but useless. Use F1, AUC."),
        ("Q 5(c) - Answer: 2", "Different components of confusion matrix", "Precision=TP/(TP+FP), Specificity=TN/(TN+FP). Different purposes."),
        ("Q 5(d) - Answer: 2", "True Positive Rate vs False Positive Rate", "ROC: TPR (y) vs FPR (x) across thresholds. AUC = threshold-independent."),
        ("Q 5(e) - Answer: 2", "Low training error and high test error", "Overfitting = memorizes training, fails to generalize. Underfitting = high both."),
        ("Q 5(f) - Answer: 3", "Mean Squared Error (MSE)", "MSE squares errors, heavily penalizing outliers. MAE, MAD more robust."),
        ("Q 5(g) - Answer: 2", "(FP + FN) / (TP + TN + FP + FN)", "Error = wrong/total = (FP+FN)/Total = 1 - Accuracy."),
        ("Q 5(h) - Answer: 2", "Underfitting", "High bias = oversimplified = underfitting. High variance = overfitting."),
    ]

    for qnum, ans, exp in explanations_e:
        pdf.set_font('DejaVu', 'B', 10)
        pdf.set_text_color(0, 100, 100)
        pdf.cell(0, 6, qnum)
        pdf.ln()
        pdf.set_text_color(0, 128, 0)
        pdf.cell(0, 5, ans)
        pdf.ln()
        pdf.set_text_color(0, 0, 0)
        pdf.set_font('DejaVu', '', 9)
        pdf.multi_cell(0, 4, exp)
        pdf.ln(2)

    # Sections F and G
    pdf.section_title("SECTION F: Ensemble Methods - Explanations")

    explanations_f = [
        ("Q 6(a) - Answer: 2", "Variance", "Bagging trains independent models, averages them. Averaging reduces variance, not bias."),
        ("Q 6(b) - Answer: 2", "Sequential, focusing on previous errors", "Boosting is SEQUENTIAL - each model focuses on previous mistakes. Reduces bias."),
        ("Q 6(c) - Answer: 2", "Sampling with replacement", "Bootstrap = WITH replacement. Creates diverse datasets."),
        ("Q 6(d) - Answer: 2", "Only if p > 0.5", "Condorcet: if p>0.5, more = better. If p<0.5, more = WORSE."),
    ]

    for qnum, ans, exp in explanations_f:
        pdf.set_font('DejaVu', 'B', 10)
        pdf.set_text_color(0, 100, 100)
        pdf.cell(0, 6, qnum)
        pdf.ln()
        pdf.set_text_color(0, 128, 0)
        pdf.cell(0, 5, ans)
        pdf.ln()
        pdf.set_text_color(0, 0, 0)
        pdf.set_font('DejaVu', '', 9)
        pdf.multi_cell(0, 4, exp)
        pdf.ln(2)

    pdf.add_page()
    pdf.section_title("SECTION G: Recommender Systems - Explanations")

    explanations_g = [
        ("Q 7(a) - Answer: 2", "Behavior and preferences of similar users", "CF uses user behavior (ratings, purchases) - no item content needed."),
        ("Q 7(b) - Answer: 3", "Jaccard similarity", "Jaccard for binary data. Pearson/Cosine for ratings."),
    ]

    for qnum, ans, exp in explanations_g:
        pdf.set_font('DejaVu', 'B', 10)
        pdf.set_text_color(0, 100, 100)
        pdf.cell(0, 6, qnum)
        pdf.ln()
        pdf.set_text_color(0, 128, 0)
        pdf.cell(0, 5, ans)
        pdf.ln()
        pdf.set_text_color(0, 0, 0)
        pdf.set_font('DejaVu', '', 9)
        pdf.multi_cell(0, 4, exp)
        pdf.ln(2)

    pdf.horizontal_line()
    pdf.chapter_title("Key Patterns to Remember", 12)
    patterns = [
        "1. Unsupervised vs Supervised: Clustering = unsupervised (no labels)",
        "2. Parametric vs Non-parametric: kNN = non-parametric (no model)",
        "3. Sequential vs Parallel: Boosting = sequential, Bagging = parallel",
        "4. Extraction vs Selection: Extraction = new features, Selection = original",
        "5. Bias vs Variance: High k = high bias, Low k = high variance",
        "6. Distance metrics: Euclidean for continuous, Hamming for categorical"
    ]
    for p in patterns:
        pdf.body_text(p)

    pdf.output("D:/Final Year/Advanced ML/Lectures/MCQ_Practice/Advanced_ML_50Q_Answer_Key.pdf")
    print("Created: Advanced_ML_50Q_Answer_Key.pdf")


def create_sample_test_answers_pdf():
    pdf = ExamPDF()
    pdf.add_page()

    # Title
    pdf.chapter_title("Sample Class Test - Answer Booklet with Explanations", 16)
    pdf.horizontal_line()

    # Q1a
    pdf.question_number("Q 1(a) - Support Vector Machines (SVMs)")
    pdf.set_font('DejaVu', 'B', 11)
    pdf.set_text_color(0, 128, 0)
    pdf.cell(0, 6, "Correct Answer: 3")
    pdf.ln()
    pdf.set_text_color(0, 0, 0)
    pdf.set_font('DejaVu', 'I', 10)
    pdf.multi_cell(0, 5, "Kernels are used to implicitly map the feature space into a high dimensional space, when extending SVMs to deal with data that cannot be separated well in the original space.")
    pdf.ln(2)
    pdf.set_font('DejaVu', '', 9)
    pdf.multi_cell(0, 4, "Option 1 INCORRECT: SVM finds the MAXIMUM MARGIN hyperplane, not any random separation.")
    pdf.multi_cell(0, 4, "Option 2 INCORRECT: Slack variables handle SOFT MARGINS for non-separable data.")
    pdf.multi_cell(0, 4, "Option 3 CORRECT: The kernel trick enables non-linear boundaries in transformed space.")
    pdf.multi_cell(0, 4, "Option 4 INCORRECT: SVMs use quadratic programming, not gradient descent.")
    pdf.ln(3)

    # Q1b
    pdf.question_number("Q 1(b) - Precision and Recall")
    pdf.set_font('DejaVu', 'B', 11)
    pdf.set_text_color(0, 128, 0)
    pdf.cell(0, 6, "Correct Answer: 3")
    pdf.ln()
    pdf.set_text_color(0, 0, 0)
    pdf.set_font('DejaVu', 'I', 10)
    pdf.multi_cell(0, 5, "Accuracy is not always the best effectiveness measure for a classifier.")
    pdf.ln(2)
    pdf.set_font('DejaVu', '', 9)
    pdf.multi_cell(0, 4, "Option 1 INCORRECT: There is typically a TRADE-OFF - increasing recall often DECREASES precision.")
    pdf.multi_cell(0, 4, "Option 2 INCORRECT: 'Always' makes this false.")
    pdf.multi_cell(0, 4, "Option 3 CORRECT: For imbalanced data, accuracy is misleading.")
    pdf.multi_cell(0, 4, "Option 4 INCORRECT: Good training accuracy does NOT guarantee test accuracy - this is overfitting.")
    pdf.ln(3)

    # Q1c
    pdf.question_number("Q 1(c) - Logistic Regression")
    pdf.set_font('DejaVu', 'B', 11)
    pdf.set_text_color(0, 128, 0)
    pdf.cell(0, 6, "Correct Answer: 3")
    pdf.ln()
    pdf.set_text_color(0, 0, 0)
    pdf.set_font('DejaVu', 'I', 10)
    pdf.multi_cell(0, 5, "Logistic regression uses logarithmic functions for predicting continuous valued outputs.")
    pdf.ln(2)
    pdf.set_font('DejaVu', '', 9)
    pdf.multi_cell(0, 4, "Options 1, 2, 4 are TRUE statements about logistic regression.")
    pdf.multi_cell(0, 4, "Option 3 is FALSE: Logistic regression does NOT predict continuous outputs. It uses sigmoid for PROBABILITY outputs between 0-1 for CLASSIFICATION tasks.")
    pdf.ln(3)

    # Q1d
    pdf.question_number("Q 1(d) - kNN Tunable Parameter")
    pdf.set_font('DejaVu', 'B', 11)
    pdf.set_text_color(0, 128, 0)
    pdf.cell(0, 6, "Correct Answer: 3")
    pdf.ln()
    pdf.set_text_color(0, 0, 0)
    pdf.set_font('DejaVu', 'I', 10)
    pdf.multi_cell(0, 5, "Number of nearest neighbours")
    pdf.ln(2)
    pdf.set_font('DejaVu', '', 9)
    pdf.multi_cell(0, 4, "The value of k is THE primary hyperparameter in kNN. Small k = overfitting, large k = underfitting. Options 1, 2, 4 relate to other algorithms.")
    pdf.ln(3)

    # Q1e
    pdf.question_number("Q 1(e) - Distance Metrics for Continuous Features")
    pdf.set_font('DejaVu', 'B', 11)
    pdf.set_text_color(0, 128, 0)
    pdf.cell(0, 6, "Correct Answer: 1")
    pdf.ln()
    pdf.set_text_color(0, 0, 0)
    pdf.set_font('DejaVu', 'I', 10)
    pdf.multi_cell(0, 5, "Euclidean Distance")
    pdf.ln(2)
    pdf.set_font('DejaVu', '', 9)
    pdf.multi_cell(0, 4, "Euclidean is most common/appropriate for continuous features - measures straight-line distance. Hamming is for CATEGORICAL features. Minkowski 0-norm is not a valid metric.")
    pdf.ln(3)

    # Q1f
    pdf.add_page()
    pdf.question_number("Q 1(f) - Neural Network Training")
    pdf.set_font('DejaVu', 'B', 11)
    pdf.set_text_color(0, 128, 0)
    pdf.cell(0, 6, "Correct Answer: 1")
    pdf.ln()
    pdf.set_text_color(0, 0, 0)
    pdf.set_font('DejaVu', 'I', 10)
    pdf.multi_cell(0, 5, "Gradient Descent")
    pdf.ln(2)
    pdf.set_font('DejaVu', '', 9)
    pdf.multi_cell(0, 4, "Gradient descent (SGD, Adam, etc.) is the standard algorithm for neural network training. ID3 is for decision trees, shortest path for graphs.")
    pdf.ln(3)

    # Q1g
    pdf.question_number("Q 1(g) - Classification Error Formula")
    pdf.set_font('DejaVu', 'B', 11)
    pdf.set_text_color(0, 128, 0)
    pdf.cell(0, 6, "Correct Answer: 1")
    pdf.ln()
    pdf.set_text_color(0, 0, 0)
    pdf.set_font('DejaVu', 'I', 10)
    pdf.multi_cell(0, 5, "(FP + FN) / (TP + TN + FP + FN)")
    pdf.ln(2)
    pdf.set_font('DejaVu', '', 9)
    pdf.multi_cell(0, 4, "Error = (Total Mistakes) / (Total Predictions) = (FP + FN) / Total. Option 4 gives Accuracy, not Error.")
    pdf.ln(3)

    # Q1h
    pdf.question_number("Q 1(h) - Neural Network Properties")
    pdf.set_font('DejaVu', 'B', 11)
    pdf.set_text_color(0, 128, 0)
    pdf.cell(0, 6, "Correct Answer: 2")
    pdf.ln()
    pdf.set_text_color(0, 0, 0)
    pdf.set_font('DejaVu', 'I', 10)
    pdf.multi_cell(0, 5, "Can represent any bounded continuous function")
    pdf.ln(2)
    pdf.set_font('DejaVu', '', 9)
    pdf.multi_cell(0, 4, "This is the Universal Approximation Theorem - NNs with hidden layer can approximate any bounded continuous function. Option 1: FALSE - NNs CAN overfit. Option 3: FALSE - No Free Lunch. Option 4: FALSE - NNs are 'black boxes'.")
    pdf.ln(3)

    # Q1i
    pdf.question_number("Q 1(i) - Cross-Validation Strategy")
    pdf.set_font('DejaVu', 'B', 11)
    pdf.set_text_color(0, 128, 0)
    pdf.cell(0, 6, "Correct Answer: 2")
    pdf.ln()
    pdf.set_text_color(0, 0, 0)
    pdf.set_font('DejaVu', 'I', 10)
    pdf.multi_cell(0, 5, "Leave one-subject out cross validation")
    pdf.ln(2)
    pdf.set_font('DejaVu', '', 9)
    pdf.multi_cell(0, 4, "For human activity recognition with multiple subjects, LOSO is gold standard. It ensures no data from test subject appears in training - realistic generalization estimate. Other methods mix subject data between train/test causing data leakage.")
    pdf.ln(3)

    # Q1j
    pdf.question_number("Q 1(j) - Decision Trees")
    pdf.set_font('DejaVu', 'B', 11)
    pdf.set_text_color(0, 128, 0)
    pdf.cell(0, 6, "Correct Answer: 1")
    pdf.ln()
    pdf.set_text_color(0, 0, 0)
    pdf.set_font('DejaVu', 'I', 10)
    pdf.multi_cell(0, 5, "Decision Trees are difficult for humans to interpret")
    pdf.ln(2)
    pdf.set_font('DejaVu', '', 9)
    pdf.multi_cell(0, 4, "This is FALSE - Decision trees are MOST interpretable models! Clear if-then rules as flowcharts. Options 2, 3, 4 are all TRUE statements about decision trees.")
    pdf.ln(3)

    # Summary Table
    pdf.add_page()
    pdf.section_title("Summary Table")
    pdf.set_font('DejaVu', 'B', 10)

    pdf.cell(50, 7, "Question", border=1, align='C')
    pdf.cell(30, 7, "Answer", border=1, align='C')
    pdf.cell(100, 7, "Topic", border=1, align='C')
    pdf.ln()

    pdf.set_font('DejaVu', '', 10)
    summary = [
        ("Q 1(a)", "3", "Support Vector Machines"),
        ("Q 1(b)", "3", "Precision/Recall/Accuracy"),
        ("Q 1(c)", "3", "Logistic Regression"),
        ("Q 1(d)", "3", "kNN Parameters"),
        ("Q 1(e)", "1", "Distance Metrics"),
        ("Q 1(f)", "1", "Neural Network Training"),
        ("Q 1(g)", "1", "Classification Error"),
        ("Q 1(h)", "2", "Neural Network Properties"),
        ("Q 1(i)", "2", "Cross-Validation"),
        ("Q 1(j)", "1", "Decision Trees"),
    ]

    for q, a, t in summary:
        pdf.cell(50, 6, q, border=1, align='C')
        pdf.cell(30, 6, a, border=1, align='C')
        pdf.cell(100, 6, t, border=1)
        pdf.ln()

    pdf.horizontal_line()
    pdf.section_title("Key Takeaways for MCQs")
    tips = [
        "1. Watch for absolute statements - 'always', 'never', 'only' often indicate incorrect options.",
        "2. Know the trade-offs - Precision vs Recall, Bias vs Variance.",
        "3. Understand metric limitations - Accuracy fails for imbalanced data.",
        "4. Know algorithm characteristics - SVM uses QP not gradient descent, kNN is lazy.",
        "5. Validation strategy matters - For subject-based data, use leave-one-subject-out."
    ]
    for tip in tips:
        pdf.body_text(tip)

    pdf.output("D:/Final Year/Advanced ML/Lectures/MCQ_Practice/Sample_Class_Test_Answer_Booklet.pdf")
    print("Created: Sample_Class_Test_Answer_Booklet.pdf")


if __name__ == "__main__":
    print("Generating PDFs...")
    create_exam_pdf()
    create_answer_key_pdf()
    create_sample_test_answers_pdf()
    print("All PDFs generated successfully!")
