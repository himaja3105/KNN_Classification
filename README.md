KNN_Classification

# 🍷 Wine Quality Analysis Using Machine Learning

## 📌 Project Overview

Wine Quality Analysis is a Machine Learning classification project that focuses on predicting the quality of wine based on its physicochemical properties.

The project involves analyzing the dataset, understanding relationships between different chemical characteristics, preprocessing the data, and building a K-Nearest Neighbors (KNN) classification model to predict wine quality.

## 🎯 Project Objective

The main objective is to develop a Machine Learning model that can classify wine quality based on its chemical properties and evaluate the model's performance using different classification metrics.

## 📊 Dataset Information

The dataset contains physicochemical properties of wine that influence its quality.

**Input Features:**
- Fixed Acidity
- Volatile Acidity
- Citric Acid
- Residual Sugar
- Chlorides
- Free Sulfur Dioxide
- Total Sulfur Dioxide
- Density
- pH
- Sulphates
- Alcohol

**Target Variable:**
- Quality

## 🛠️ Technologies & Libraries Used

- **Python** – Programming language
- **Pandas** – Data manipulation and analysis
- **NumPy** – Numerical computations
- **Matplotlib** – Data visualization
- **Seaborn** – Statistical data visualization
- **Scikit-learn** – Machine Learning model development and evaluation
- **Pickle** – Model serialization
- **Flask** – Model deployment
- **HTML & CSS** – Frontend development

## ⚙️ Project Workflow

1. Importing the required libraries.
2. Loading and understanding the dataset.
3. Performing Exploratory Data Analysis (EDA).
4. Analyzing data distributions and feature relationships.
5. Handling data preprocessing.
6. Splitting the dataset into training and testing sets.
7. Building the K-Nearest Neighbors (KNN) classification model.
8. Evaluating the model performance.
9. Saving the trained model using Pickle.
10. Loading the saved model for predictions.
11. Deploying the model using Flask.

## 🤖 Machine Learning Algorithm

**K-Nearest Neighbors (KNN) Classification**

KNN is a supervised Machine Learning algorithm that classifies a data point based on the majority class among its nearest neighbors.

In this project, KNN is used to predict wine quality based on the chemical properties of the wine.

## 📈 Model Evaluation

The model performance is evaluated using the following classification metrics:

- Accuracy Score
- Confusion Matrix
- Precision
- Recall
- F1-Score

These metrics help understand how effectively the model predicts different wine quality classes.

## 🚀 Deployment

The trained Machine Learning model is saved as a Pickle file and integrated with a Flask application.

A simple web interface allows users to provide input values and obtain wine quality predictions.

## 📌 Conclusion

This project demonstrates the application of Machine Learning classification techniques in predicting wine quality using physicochemical properties.

It provides practical experience in data analysis, visualization, preprocessing, model development, evaluation, and deployment.
