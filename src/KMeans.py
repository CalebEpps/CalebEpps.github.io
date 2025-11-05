#!/home/keyofsing/Projects/AI/venv/bin/python


import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.metrics import adjusted_rand_score

class KMeans:
    
    def __init__(self, k=3):
        self.k = k
        self.centroids = None

    @staticmethod
    def euclidean_distance(point, centroids):
        return np.sqrt(np.sum((centroids - point)**2, axis=1)) # Euclidean Distance Formula
    
    def fit(self, X, max_iter=200):
        # Random centroids within data range
        self.centroids = np.random.uniform(
            np.amin(X, axis=0), np.amax(X, axis=0),
            size=(self.k, X.shape[1])
        )

        for _ in range(max_iter):
            # Assign clusters
            labels = []
            for point in X:
                distances = KMeans.euclidean_distance(point, self.centroids)
                labels.append(np.argmin(distances))
            y = np.array(labels)

            # Recompute centroids
            cluster_centers = []
            for i in range(self.k):
                indices = np.where(y == i)[0]
                if len(indices) == 0:
                    cluster_centers.append(self.centroids[i])
                else:
                    cluster_centers.append(np.mean(X[indices], axis=0))
            
            cluster_centers = np.vstack(cluster_centers)

            # Check convergence
            if np.allclose(self.centroids, cluster_centers, atol=1e-4):
                break
            self.centroids = cluster_centers

        return y

    
        
