import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('Exam.csv')

df["GPA"] = (df['Math'] + df['Science'] + df['English']) / 3
print(df)

fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(15, 9))
ax1.bar(df['Name'], df ['Math'])
ax1.set_title('Math')
ax1.set_xlabel('Students')
ax1.set_ylabel('Score')

ax2.bar(df['Name'], df ['Science'])
ax2.set_title("Science")
ax2.set_xlabel("Students")
ax2.set_ylabel("Score")


ax3.bar(df['Name'], df ['English'])
ax3.set_title('English')
ax3.set_xlabel('Students')
ax3.set_ylabel('Score')

plt.tight_layout()
plt.show()