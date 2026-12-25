# PROJECT 01: EXPLORATORY DATA ANALYSIS
# Dataset: Titanic

# STEP 1: Import Libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# STEP 2: Load Dataset

df = pd.read_csv("dataset/titanic.csv")

print("\n========== DATASET LOADED ==========")
print(df.head())

# STEP 3: Explore Dataset

print("\n========== FIRST 5 ROWS ==========")
print(df.head())

print("\n========== LAST 5 ROWS ==========")
print(df.tail())

print("\n========== DATASET INFORMATION ==========")
df.info()

print("\n========== STATISTICAL SUMMARY ==========")
print(df.describe())

# STEP 4: Check Missing Values

print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# STEP 5: Handle Missing Values

# Fill missing Age values with median
df['Age'] = df['Age'].fillna(df['Age'].median())

# Fill missing Embarked values with mode
df['Embarked'] = df['Embarked'].fillna(
    df['Embarked'].mode()[0]
)

# Remove Cabin column because many values are missing
df.drop(columns=['Cabin'], inplace=True)

print("\n========== MISSING VALUES AFTER CLEANING ==========")
print(df.isnull().sum())

# STEP 6: Remove Duplicate Rows

print("\nDuplicate rows:", df.duplicated().sum())

df.drop_duplicates(inplace=True)

print("Duplicates after cleaning:", df.duplicated().sum())

# STEP 7: Grouping and Aggregation

print("\n========== SURVIVAL RATE BY GENDER ==========")

gender_survival = df.groupby('Sex')['Survived'].mean()
print(gender_survival)

print("\n========== SURVIVAL RATE BY CLASS ==========")

class_survival = df.groupby('Pclass')['Survived'].mean()
print(class_survival)

print("\n========== AVERAGE AGE BY GENDER ==========")

average_age = df.groupby('Sex')['Age'].mean()
print(average_age)

# STEP 8: Statistical Analysis

print("\n========== AGE STATISTICS ==========")

print("Average Age:", df['Age'].mean())
print("Maximum Age:", df['Age'].max())
print("Minimum Age:", df['Age'].min())

print("\n========== FARE STATISTICS ==========")

print("Average Fare:", df['Fare'].mean())
print("Maximum Fare:", df['Fare'].max())
print("Minimum Fare:", df['Fare'].min())

# STEP 9: Data Visualization

# Survival by Gender

sns.barplot(data=df, x='Sex', y='Survived')

plt.title("Survival Rate by Gender")
plt.xlabel("Gender")
plt.ylabel("Survival Rate")

plt.savefig("outputs/survival_by_gender.png")
plt.show()

# Survival by Passenger Class

sns.barplot(data=df, x='Pclass', y='Survived')

plt.title("Survival Rate by Passenger Class")
plt.xlabel("Passenger Class")
plt.ylabel("Survival Rate")

plt.savefig("outputs/survival_by_class.png")
plt.show()

# Age Distribution

plt.figure(figsize=(8, 5))

sns.histplot(df['Age'], bins=20, kde=True)

plt.title("Age Distribution of Passengers")
plt.xlabel("Age")
plt.ylabel("Number of Passengers")

plt.show()

# STEP 10: Final Insights

print("\n========== FINAL INSIGHTS ==========")

print("1. Survival rate by gender:")
print(gender_survival)

print("\n2. Survival rate by passenger class:")
print(class_survival)

print("\n3. Average passenger age:", round(df['Age'].mean(), 2))

print("\n4. Average ticket fare:", round(df['Fare'].mean(), 2))

print("\nEDA PROJECT COMPLETED SUCCESSFULLY!")