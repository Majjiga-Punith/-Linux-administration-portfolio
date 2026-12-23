
from sklearn.datasets import load_iris

iris = load_iris()


print("feature names:")
print(iris.feature_names)

print("\nTarget name:")
print(iris.target_names)

print("\nDataset shape:")
print(iris.data.shape)

print("\nfirst five flowers measurment:")
print(iris.data[:5])


print("\nfirst five target values:")
print(iris.target[:5])
