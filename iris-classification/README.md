/# Iris Flower Classification

## Project Overview

This project uses Machine Learning to classify Iris flowers into three species:

- Setosa
- Versicolor
- Virginica

A Decision Tree Classification algorithm is used to learn patterns from flower measurements and predict the species of a flower.

The project uses the built-in Iris dataset provided by Scikit-learn.

## Project Objective

The objective of this project is to build a machine-learning model that can:

- Learn from Iris flower measurement data.
- Identify patterns associated with different flower species.
- Predict the species of flowers using their measurements.
- Evaluate prediction performance using accuracy and a confusion matrix.

## Dataset

This project uses the Iris dataset available through Scikit-learn.

The dataset contains:

- 150 flower samples.
- 4 numerical features.
- 3 target species.

### Features

The model uses four measurements:

1. Sepal length
2. Sepal width
3. Petal length
4. Petal width

### Target Classes

The target species are:

- 0 — Setosa
- 1 — Versicolor
- 2 — Virginica

## Technologies Used

- **Python:** Main programming language.
- **Scikit-learn:** Used to load the dataset, train the model, make predictions, and evaluate performance.
- **Decision Tree Classifier:** Machine-learning algorithm used for classification.
- **VS Code / Ubuntu (WSL2):** Development environment.
- **Git and GitHub:** Version control and project hosting.

## Model Development

The project follows these steps:

1. Load the Iris dataset using Scikit-learn.
2. Separate the dataset into features (X) and target labels (y).
3. Split the data into:
   - 80% training data (120 samples).
   - 20% testing data (30 samples).
4. Create a Decision Tree Classifier.
5. Train the model using `model.fit()`.
6. Generate predictions using `model.predict()`.
7. Evaluate the model using accuracy and a confusion matrix.
8. Test the trained model with new flower measurements.

## Model Evaluation

The model was evaluated using two methods:

### Accuracy Score

Accuracy measures the percentage of correct predictions made by the model.
The model achieved 100% accuracy on this particular 30-sample test split. This result does not guarantee the same accuracy on other unseen data.

### Confusion Matrix

The confusion matrix compares actual species labels with predicted species labels.

The results showed that all 30 test samples were classified correctly, with no misclassifications.

## Visualizations

This project includes three visualizations to help understand the dataset and model performance.

### 1. Iris Species Distribution

The scatter plot compares petal length and petal width across the three Iris species. Each colour represents a different species.

![Iris Species Distribution](iris_data.png)

### 2. Confusion Matrix

The confusion matrix visualizes the comparison between actual and predicted species. Diagonal values represent correct predictions, while values outside the diagonal represent misclassifications.

![Confusion Matrix](confusion_matrix.png)

### 3. Feature Importance

The feature importance chart shows the relative contribution of each measurement to the decisions made by the trained Decision Tree. In this model, petal length has the highest importance score.

![Feature Importance](feature_importance.png)

## Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/Majjiga-Punith/-Linux-administration-portfolio.git
```

### 2. Navigate to the project directory

```bash
cd ./-Linux-administration-portfolio/iris-classification
```

### 3. Create a virtual environment

```bash
python3 -m venv .venv
```

### 4. Activate the virtual environment

```bash
source .venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the main program

```bash
python iris_model.py
```

### Generate the dataset visualization

```bash
python iris_data.py
```
This generates `iris_data.png`.

Running `iris_model.py` generates `confusion_matrix.png` and `feature_importance.png`.

## Project Structure

```text
iris-classification/
│
├── iris_model.py
├── iris_data.py
├── train_test.py
├── iris_data.png
├── confusion_matrix.png
├── feature_importance.png
├── README.md
├── requirements.txt
└── .gitignore
```
