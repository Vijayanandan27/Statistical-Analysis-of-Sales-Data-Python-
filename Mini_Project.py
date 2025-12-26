# -*- coding: utf-8 -*-
"""
Created on Sat Nov 15 16:25:21 2025

@author: admin
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import ttest_ind

SD = pd.read_csv(r'D:\01. Portfolio projects\Python Practice\Mini Project\sales_data_mini_project.csv') # Uploading the file

SD.info() #checking the column and Data type

SD.describe()

SD.head()

mean = SD['Total_Sales'].mean() # Calculating Mean

print('Avergae Total Sales:', mean)

median = SD['Total_Sales'].median() # Calculating Median

print('Median of Total Sales', median)

variance = SD['Total_Sales'].var() # Calculating variance

print('Variance of Total_Sales', round(variance,2))

std = SD['Total_Sales'].std()  # Calculating Std

print('Standard deviation of Total Sales', round(std,2))

Range = SD['Total_Sales'].max() - SD['Total_Sales'].min()  # Calculating Range

print('Range of Total Sales', Range)

Q1= SD['Total_Sales'].quantile(0.25) # IQR Value

Q3= SD['Total_Sales'].quantile(0.75)

IQR = Q3-Q1

print('IQR Value', IQR)

# Probability Calculations

# Probability Total Sales > Mean

Prob_HighSales = (SD['Total_Sales'] > mean).mean()

print('Probability that Total Sales > Average', Prob_HighSales )

# Probability by Region

Prob_region = SD['Region'].value_counts(normalize = True)

print('Probability for the Region', Prob_region )

# Probability Top 25% Sales

Q3= SD['Total_Sales'].quantile(0.75)

Prob_Top25 = (SD['Total_Sales'] > Q3).mean()

print('Probability of High Sales (Top 25%)', Prob_Top25)

# Probability of Outliers

Q1= SD['Total_Sales'].quantile(0.25) # IQR Value

Q3= SD['Total_Sales'].quantile(0.75)

IQR = Q3-Q1

lower = Q1-1.5 * IQR

upper = Q3+1.5 * IQR

prob_outliers = ((SD['Total_Sales'] < lower) | (SD['Total_Sales'] > upper)).mean()

print('Probability of Outliers', prob_outliers)

# Independent t-test

Furniture = SD[SD['Category'] == 'Furniture']['Total_Sales']
Electronics = SD[SD['Category'] =='Electronics']['Total_Sales']

t_stat, p_value = ttest_ind(Furniture, Electronics, equal_var=False)

print("T-statistic value:", round(t_stat,2))
print("P-value:", round(p_value,2))

# Histogram of Total Sales

plt.figure(figsize=(8,5))
plt.hist(SD['Total_Sales'],bins=10,edgecolor='black')
plt.title('Histogram of total sales')
plt.xlabel('Totsl Sales')
plt.ylabel('Frquency')
plt.savefig('Histogram of Total Sales')
plt.show()

# Boxplot of Total Sales

plt.figure(figsize=(10,12))
plt.boxplot(SD['Total_Sales'])
plt.title('Total Sales - Box Plot')
plt.ylabel('Sales Ampount')
plt.savefig('Boxplot of Total Sales')
plt.show()

# Average Sales by Region

plt.figure(figsize=(10,12))
SD.groupby('Region')['Total_Sales'].mean().plot(kind='bar')
plt.title('Avg Sales by Region')
plt.ylabel('Total Sales')
plt.savefig('Average Sales by Region')
plt.show()

























