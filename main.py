import pandas as pd
from src.preprocessing import preprocess_data
from src.clustering import run_kmeans
from src.visualization import plot_clusters


# Load Dataset
data = pd.read_csv("data/mall_customers.csv")


# Preprocessing
X_pca, data = preprocess_data(data)


# Run KMeans
model, labels = run_kmeans(X_pca, k=5)


# Save cluster labels
data["Cluster"] = labels


# Plot clusters
plot_clusters(X_pca, labels, model.cluster_centers_)


# Cluster Analysis
print(data.groupby("Cluster").mean())