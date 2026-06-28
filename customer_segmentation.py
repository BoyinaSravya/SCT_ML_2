# Customer Segmentation using K-Means Clustering

import pandas as pd
import matplotlib.pyplot as plt
import os

from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score


# Create graphs folder
os.makedirs("graphs", exist_ok=True)


# Load Dataset
df = pd.read_csv("Mall_Customers.csv")


# Select features
X = df[
    [
        'Annual Income (k$)',
        'Spending Score (1-100)'
    ]
]


# -----------------------------
# Elbow Method
# -----------------------------

wcss = []

for i in range(1, 11):

    model = KMeans(
        n_clusters=i,
        random_state=42,
        n_init=10
    )

    model.fit(X)

    wcss.append(model.inertia_)



plt.figure(figsize=(6,4))

plt.plot(
    range(1,11),
    wcss,
    marker='o'
)

plt.title("Elbow Method")
plt.xlabel("Number of Clusters")
plt.ylabel("WCSS")


# Save + Display

plt.savefig(
    "graphs/elbow_method.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

plt.close()



# -----------------------------
# Find Best Cluster
# -----------------------------

best_score = -1
best_cluster = 0


for i in range(2,11):

    model = KMeans(
        n_clusters=i,
        random_state=42,
        n_init=10
    )

    labels = model.fit_predict(X)

    score = silhouette_score(
        X,
        labels
    )


    if score > best_score:

        best_score = score
        best_cluster = i



# -----------------------------
# Final Model
# -----------------------------

kmeans = KMeans(
    n_clusters=best_cluster,
    random_state=42,
    n_init=10
)


clusters = kmeans.fit_predict(X)


df["Cluster"] = clusters



# Result

print("Customer Segmentation Result")
print("----------------------------")

print(
    f"Best Cluster: {best_cluster}"
)

print(
    f"Silhouette Score: {best_score:.3f}"
)


print("\nCluster Summary:")


summary = df.groupby("Cluster")[
    [
        'Annual Income (k$)',
        'Spending Score (1-100)'
    ]
].mean().round(2)


print(summary)



# -----------------------------
# Customer Segmentation Graph
# -----------------------------

plt.figure(figsize=(8,6))


plt.scatter(
    X['Annual Income (k$)'],
    X['Spending Score (1-100)'],
    c=clusters,
    cmap="viridis",
    s=60
)



# Centroids

plt.scatter(
    kmeans.cluster_centers_[:,0],
    kmeans.cluster_centers_[:,1],
    s=250,
    marker="X",
    label="Centroids"
)



plt.title(
    "Customer Segmentation using K-Means"
)

plt.xlabel(
    "Annual Income (k$)"
)

plt.ylabel(
    "Spending Score (1-100)"
)


plt.legend()


plt.colorbar(
    label="Cluster"
)



# Save + Display

plt.savefig(
    "graphs/customer_segmentation.png",
    dpi=300,
    bbox_inches="tight"
)


plt.show()

plt.close()