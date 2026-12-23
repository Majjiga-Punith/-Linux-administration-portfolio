from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split


iris = load_iris()


X = iris.data 
Y = iris.target

X_train, X_test, Y_train, Y_test = train_test_split(
X, Y, test_size=0.2, random_state=42
 
 )


print("Original dataset:", X.shape)
print("Training features:", X_train.shape)
print("Testing features:", X_test.shape)
print("Training label:", Y_train.shape)
print("Testing label:", Y_test.shape)
