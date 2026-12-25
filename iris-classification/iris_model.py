# Import required libraries
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt

# Load the Iris dataset
iris = load_iris()


# Separate features and target
X = iris.data
y = iris.target


# Split the dataset into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


# Create the machine-learning model
model = DecisionTreeClassifier(random_state=42)


# Train the model
model.fit(X_train, y_train)


# Make predictions using test features
y_pred = model.predict(X_test)


# Calculate model accuracy
accuracy = accuracy_score(y_test, y_pred)

print("\n===== MODEL ACCURACY =====")
print(f"Model Accuracy: {accuracy * 100:.2f}%")


# Generate confusion matrix
cm = confusion_matrix(y_test, y_pred)

print("\n===== CONFUSION MATRIX =====")
print(cm)

# Create confusion matrix visualization
display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=iris.target_names
)

display.plot(cmap="Blues", values_format="d")

plt.title("Iris Classification - Confusion Matrix")
plt.savefig("confusion_matrix.png", dpi=150, bbox_inches="tight")
plt.close()

# Get feature importance values
importances = model.feature_importances_

print("\n===== FEATURE IMPORTANCE =====")

for feature, importance in zip(iris.feature_names, importances):
    print(f"{feature}: {importance:.4f}")


# Create feature importance chart
plt.figure(figsize=(8, 5))

plt.barh(iris.feature_names, importances)

plt.xlabel("Importance")
plt.ylabel("Flower Measurements")
plt.title("Iris Classification - Feature Importance")

plt.tight_layout()

plt.savefig("feature_importance.png", dpi=150, bbox_inches="tight")
plt.close()


# Display species reference
print("\n===== SPECIES REFERENCE =====")
print("0 = setosa")
print("1 = versicolor")
print("2 = virginica")

# Display numerical predictions and actual values
print("\n===== NUMERICAL RESULTS =====")
print("\nPredicted species:", y_pred)
print("\nActual species:   ", y_test)


# Convert numerical predictions into species names
predicted_species = iris.target_names[y_pred]
actual_species = iris.target_names[y_test]

# Display species names
print("\n===== SPECIES NAME RESULTS =====")
print("\nPredicted species:", predicted_species)
print("\nActual species:   ", actual_species)

# Predict a new flower
new_flower = [[5.9, 3.0, 4.2, 1.5]]

prediction = model.predict(new_flower)


# Convert prediction number into species name
species = iris.target_names[prediction[0]]

# Display new flower prediction
print("\n===== NEW FLOWER PREDICTION =====")
print("Flower measurements:", new_flower[0])
print("Predicted species number:", prediction[0])
print("Predicted species name:", species)
