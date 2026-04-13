# Adult Income Classification
Machine Learning Project (HCMUT 252)

## Dataset
URL: https://archive.ics.uci.edu/dataset/2/adult

## Download dataset
```bash
python download_dataset.py
```

## Overview
The Adult Income dataset (also known as the Census Income dataset) is a widely used benchmark dataset from the UCI Machine Learning Repository.
We choose the Adult Income dataset to evaluate and compare different machine learning models for income classification.

**Dataset description**: 
32,561 instances and 14 input features, including both numerical and categorical attributes, along with one binary target variable `income`.

**The features** describe various aspects of an individual:
Demographic,  Education-related, Work-related, Social status, Financial attributes and Sampling weight.

**Target Variable**: `income`
- `<=50K`: income less than or equal to $50,000 per year
- `> 50K`: income greater than $50,000 per year

## Model
Our goal is to build and compare models for income classification. We apply four algorithms: Logistic Regression, Random Forest, SVM, and Gradient Boosting to evaluate their performance on this task.

## Run
To recreate, we use Docker to encapsulate this project.
1. Clone this repository
```bash
git clone https://github.com/ngwndeLong/adult-income-classification.git
```
2. Run Docker
```bash
docker-compose up --build
```
3. Use Jupiter Lab to run the notebooks, create your password in .env and access in localhost
```bash
http://127.0.0.0:8000
```


