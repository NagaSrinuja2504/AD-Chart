
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("student_data.csv")

# Bar chart
df = pd.read_csv("student_data.csv")
plt.figure(figsize=(8, 5))
sns.barplot(x='Study_Hours', y='Marks', data=df, palette='viridis')

plt.title('Subject-wise Marks')
plt.xlabel('Study_Hours')
plt.ylabel('Marks Obtained')

plt.show()

# Histogram
plt.figure(figsize=(8, 5))
sns.histplot(df['Marks'], bins=10, kde=True, color='Black')

plt.title('Distribution of Student Marks')
plt.xlabel('Marks Range')
plt.ylabel('Number of Students')

plt.show()

# Scatter plot
plt.figure(figsize=(8, 5))
sns.scatterplot(x='Study_Hours', y='Marks', data=df, color='red', marker='o')

plt.title('Study Hours vs Student Marks')
plt.xlabel('Hours Studied')
plt.ylabel('Marks Obtained')

plt.show()

# Box plot
plt.figure(figsize=(6, 5))
sns.boxplot(y='Sleep_Hours', data=df, color='lightblue')

plt.title('Box Plot of Sleep Hours')
plt.ylabel('Hours of Sleep')
plt.show()

# Heat map
plt.figure(figsize=(8, 6))
numeric_df = df[['Study_Hours', 'Attendance_Percent', 'Screen_Time_Hours', 'Sleep_Hours', 'Marks']]
sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm', fmt=".2f")

plt.title('Correlation Heatmap of Student Features')
plt.show()
