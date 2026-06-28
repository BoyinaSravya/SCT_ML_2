N
# 🛍️ Customer Segmentation Using K-Means Clustering

## 📌 Overview

This project performs customer segmentation using the **K-Means Clustering** algorithm.

The model groups customers based on their **Annual Income** and **Spending Score** to identify different customer segments.

This helps businesses understand customer behavior and create better marketing strategies.

---

## ✨ Features

* Performs customer segmentation using **K-Means Clustering**
* Finds optimal clusters using **Elbow Method**
* Evaluates clustering performance using **Silhouette Score**
* Creates customer cluster visualization
* Generates Elbow Method graph
* Analyzes customer spending patterns
* Displays cluster summary results
* Saves generated graphs automatically

---

## 🛠 Technologies Used

* Python
* Pandas
* Matplotlib
* Scikit-learn

---

## 🚀 How to Run

1. Clone this repository.

2. Install required libraries:

```bash
pip install -r requirements.txt
````

3. Run the project:

```bash
python customer_segmentation.py
```

---

## 📂 Project Structure

```text
CUSTOMER_SEGMENTATION/
│
│── graphs/
│   ├── elbow_method.png
│   └── customer_segmentation.png
│
│── Mall_Customers.csv
│
│── customer_segmentation.py
│
│── README.md
│
└── requirements.txt
```

---

## 📊 Dataset

Dataset Used:

**Mall Customers Dataset**

Features Used:

| Feature                | Description                |
| ---------------------- | -------------------------- |
| Annual Income (k$)     | Customer annual income     |
| Spending Score (1-100) | Customer spending behavior |

---

## 🧠 Machine Learning Algorithm

### K-Means Clustering

K-Means is an **unsupervised machine learning algorithm** used to divide data points into different groups called clusters.

Steps:

1. Select number of clusters
2. Assign customers to nearest cluster
3. Update cluster centers
4. Repeat until optimized clusters are formed

---

## 📈 Model Performance

The best number of clusters is selected using the **Elbow Method**.

The model performance is evaluated using **Silhouette Score**.

### Results:

```
Best Cluster: 5

Silhouette Score: 0.554
```

---

## 📊 Cluster Summary

| Cluster | Annual Income (k$) | Spending Score |
| ------- | ------------------ | -------------- |
| 0       | 55.30              | 49.52          |
| 1       | 86.54              | 82.13          |
| 2       | 25.73              | 79.36          |
| 3       | 88.20              | 17.11          |
| 4       | 26.30              | 20.91          |

---

## 📸 Project Output

### Elbow Method

![Elbow Method](graphs/elbow_method.png)

### Customer Segmentation

![Customer Segmentation](graphs/customer_segmentation.png)

---

## 💡 Insights

* High income and high spending customers are valuable customers.
* Low income and high spending customers can be targeted with special offers.
* High income and low spending customers need better engagement strategies.
* Customers are divided into 5 different groups based on their behavior.

---

## 📌 Future Improvements

* Add more customer features.
* Try advanced clustering algorithms.
* Create an interactive dashboard.
* Deploy the model using Flask or Streamlit.

---

⭐ Developed by Sravya Boyina as part of the SkillCraft Technology Internship