import matplotlib.pyplot as plt

def plot_clusters(X, labels, centers=None):

    plt.figure(figsize=(8,6))

    plt.scatter( X[:,0], X[:,1], c=labels, cmap="viridis")

    # Plot centroids if provided
    if centers is not None:

        plt.scatter(centers[:,0], centers[:,1], color="red", s=200, marker="X")
    plt.xlabel("PC1")
    plt.ylabel("PC2")
    plt.title("Customer Segments")

    plt.show()