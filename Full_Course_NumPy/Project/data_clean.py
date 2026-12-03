# importing necessary libaries

import pandas as pd
import numpy as np

# loading the dataset
df = pd.read_csv('D:\\NumPy\\SagarChouksey\\Project\\indian_employee_data_extracted.csv')
print(df.head())

# checking for missing values
print("Missing values in each column:")
print(df.isnull().sum())

df['Salary (INR)'] = df['Salary (INR)'].fillna(df['Salary (INR)'].mean())

df['Performance Rating'] = df['Performance Rating'].fillna(
    df['Performance Rating'].median()
)

df.replace([np.inf, -np.inf], np.nan, inplace=True)


# Remove duplicate records
df.drop_duplicates(inplace=True)

# replace negative values in 'Salary (INR)' with the mean of the column
df['Salary (INR)'] = np.where(df['Salary (INR)'] < 0, df['Salary (INR)'], df['Salary (INR)'].mean())

salary_mean = df['Salary (INR)'].mean()
salary_std = df['Salary (INR)'].std()
lower_bound = salary_mean - (3 * salary_std)
upper_bound = salary_mean + (3 * salary_std)

# remove rows where salary is too high or too low
df = df[(df['Salary (INR)'] >= lower_bound) & (df['Salary (INR)'] <= upper_bound)]

df.to_csv('cleaned_indian_employee_data_cleaned.csv', index=False)
print("Data cleaning completed. Cleaned data saved to 'cleaned_indian_employee_data_cleaned.csv'.")