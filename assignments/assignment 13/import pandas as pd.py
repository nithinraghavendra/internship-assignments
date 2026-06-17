import pandas as pd
from sklearn.cluster import KMeans

# Load dataset (example: Mall customers)
df = pd.read_csv("mall_customers.csv")

# Select important features
X = df[['Annual Income (k$)', 'Spending Score (1-100)']]

# Apply K-Means
kmeans = KMeans(n_clusters=5, random_state=0)
df['Cluster'] = kmeans.fit_predict(X)

# Display clustered data
print(df.head())