import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("student-mat.csv", sep=";")

# Average final grade for each number of past failures
average = df.groupby("failures")["G3"].mean()
print(average)

average.plot(kind="bar")
plt.title("Average final grade by past failures")
plt.xlabel("Past failures")
plt.ylabel("Average G3")
plt.tight_layout()
plt.savefig("failures_chart.png")
plt.show()