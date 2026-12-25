import matplotlib.pyplot as plt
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


# Create a scatter plot
for species_number, species_name in enumerate(iris.target_names):

    # Select flowers belonging to this species
    species_data = iris.data[iris.target == species_number]

    # Plot petal length against petal width
    plt.scatter(
        species_data[:, 2],
        species_data[:, 3],
        label=species_name
    )

# Add chart labels and title
plt.xlabel("Petal Length (cm)")
plt.ylabel("Petal Width (cm)")
plt.title("Iris Flower Classification - Species Distribution")

# Display legend
plt.legend()

# Display grid
plt.grid(True)

# Display chart
plt.savefig("iris_data.png", dpi=150, bbox_inches="tight")
