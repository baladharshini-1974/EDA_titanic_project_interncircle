Titanic Exploratory Data Analysis (EDA)

Project Overview

This project performs Exploratory Data Analysis (EDA) on the Titanic dataset using Python.

The main goal is to explore passenger information, identify missing values, clean the dataset, analyse survival rates and discover useful patterns.

Objectives

- Explore the Titanic dataset.
- Understand rows, columns and data types.
- Identify and handle missing values.
- Remove duplicate records.
- Perform grouping and aggregation.
- Calculate statistical insights.
- Create data visualizations.

Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

Project Structure

Titanic_EDA_Project/
│
├── dataset/
│   └── titanic.csv
│
├── outputs/
│   ├── survival_by_gender.png
│   └── survival_by_class.png
│
├── eda_project.py
├── README.md
└── requirements.txt


Dataset

Dataset: Titanic Dataset

Source: Kaggle Titanic Competition

The dataset contains passenger information such as:

- PassengerId
- Survived
- Pclass
- Name
- Sex
- Age
- Fare

Project Workflow

1. Data Loading
Load the Titanic dataset using Pandas.

2. Data Exploration
Use:
- head()
- tail()
- info()
- describe()

3. Missing Value Handling
Identify missing values using isnull() and handle them using fillna().

4. Duplicate Removal
Remove duplicate records using drop_duplicates().

5. Grouping and Aggregation
Analyse survival rates based on gender and passenger class.

6. Statistical Analysis
Calculate:
- Mean
- Minimum
- Maximum

7. Data Visualization
Create graphs using Matplotlib and Seaborn.

 Key Insights

The analysis helps understand:

- Survival rates by gender.
- Survival rates by passenger class.
- Passenger age distribution.
- Average passenger age.
- Average ticket fare.

How to Run the Project

1. Download the project.
2. Install the required libraries:

python -m pip install -r requirements.txt

3. Make sure the Titanic dataset is inside the dataset folder.

4. Run the Python file:

python eda_project.py

Conclusion

This project demonstrates the basic concepts of Exploratory Data Analysis using Python libraries.

It helps identify patterns, understand data distributions and extract meaningful statistical insights from the Titanic dataset.