import numpy as np
from sklearn.neighbors import NearestNeighbors

# User data: [Action, Comedy]
data = np.array([
    [5, 3],  # A
    [4, 2],  # B
    [1, 5]   # C
])

# Your data
you = np.array([[5, 2]])

# Apply KNN
model = NearestNeighbors(n_neighbors=2)
model.fit(data)

distances, indices = model.kneighbors(you)

print("Nearest Neighbors Index:", indices)
print("Distances:", distances)