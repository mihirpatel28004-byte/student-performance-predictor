import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("student-mat.csv", sep=";")

plt.scatter(df["G2"], df["G3"], alpha=0.4)
plt.title("Second period grade vs final grade")
plt.xlabel("G2")
plt.ylabel("G3")
plt.savefig("g2_vs_g3.png")
plt.show()