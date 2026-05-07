import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.decomposition import PCA


def preprocess_data(data):

    # Drop CustomerID
    data = data.drop("CustomerID", axis=1)

    # Encode Gender
    encoder = LabelEncoder()
    data["Gender"] = encoder.fit_transform(data["Gender"])

    # Feature Engineering
    data["Spending_Ratio"] = (data["Spending Score (1-100)"] / data["Annual Income (k$)"])

    # Feature Selection
    X = data[["Age", "Annual Income (k$)", "Spending Score (1-100)", "Spending_Ratio"]]

    # Scaling
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # PCA
    pca = PCA(n_components=3)
    X_pca = pca.fit_transform(X_scaled)

    return X_pca, data