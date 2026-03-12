import numpy as np
def kmeans(data, k, max_iter=100):
    centroids = data[np.random.choice(len(data), k, replace=False)]
    for _ in range(max_iter):
        dist = np.linalg.norm(data[:, None] - centroids, axis=2)
        clusters = np.argmin(dist, axis=1)
        new_centroids = np.array([data[clusters == i].mean(axis=0) for i in range(k)])
        if np.all(centroids == new_centroids):
            break
        centroids = new_centroids
    return centroids, clusters
n = int(input("Enter number of data points: "))
f = int(input("Enter number of features: "))
k = int(input("Enter number of clusters: "))
print("Enter data points:")
data = np.array([list(map(float, input().split())) for _ in range(n)])
centroids, clusters = kmeans(data, k)
print("Final centroids:")
print(centroids)
print("Cluster assignments:")
print(clusters)
