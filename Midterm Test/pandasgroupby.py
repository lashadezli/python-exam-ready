import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('Exam.csv')

# 1. Group by 'Year', select the 'Math' column, calculate the average (mean), and plot a bar chart.
df.groupby('Year')['Math'].mean().plot(kind='bar', color='purple')

# 2. Add the Matplotlib Polish
plt.title("Average Math Scores by Year")
plt.xlabel("Year")
plt.ylabel("Average Math Score")
plt.xticks(rotation=0) # Keeps the years flat (e.g., "2021" instead of sideways)

plt.tight_layout()
plt.show()