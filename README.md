# Customer Intelligence Platform

## Overview

This project is an end-to-end unsupervised machine learning system designed to analyze customer behavior and generate customer segments for business insights.

The system uses clustering techniques and dimensionality reduction to identify different types of customers based on spending behavior, income, age, and engineered behavioral features.

---

# Business Problem

Businesses often struggle to understand customer behavior and treat all customers similarly.

This project helps companies:
- identify premium customers
- detect low-engagement customers
- understand spending behavior
- improve marketing strategies
- support customer targeting

---

# Dataset

Mall Customers Dataset

Features used:
- Age
- Annual Income
- Spending Score
- Spending Ratio (engineered feature)

---

# Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn

---

# Machine Learning Pipeline

## 1. Data Preprocessing
- Removed unnecessary columns
- Encoded categorical variables
- Created new behavioral features

## 2. Feature Engineering
Created:
- Spending_Ratio = Spending Score / Annual Income

## 3. Feature Scaling
Used:
- StandardScaler

## 4. Dimensionality Reduction
Used:
- PCA (Principal Component Analysis)

Reduced dimensions while preserving approximately 96% of the original information.

## 5. Clustering Algorithms
Implemented:
- K-Means
- DBSCAN

## 6. Evaluation
Used:
- Elbow Method
- Silhouette Score

---

# Results

## K-Means
- Best K value selected using Elbow Method and Silhouette Score
- K=5 achieved the best clustering performance

## DBSCAN
- Successfully detected outliers/noise points
- Produced weaker cluster separation compared to K-Means

---

# Customer Segments Identified

Examples:
- High-income high-spending customers
- High-income low-spending customers
- Young impulsive buyers
- Conservative older customers

---

# Business Impact

This system can help businesses:
- personalize marketing campaigns
- improve customer targeting
- increase customer engagement
- identify premium customers
- detect unusual customer behavior

---

# Future Improvements

- Interactive dashboard
- Automatic K selection
- Deployment as web application
- Additional clustering algorithms

---

# Author

[Daniel]