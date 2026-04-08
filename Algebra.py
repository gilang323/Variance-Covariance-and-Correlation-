import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

#Dummy data
xData = np.array([5, 10, 7, 8, 5]) // salary in millions
yData = np.array([600, 750, 620, 700, 530]) //credit score 

covMatrix = np.cov(xData, yData)
corrMatrix = np.corrcoef(xData, yData)
corrValue = corrMatrix[0, 1]

np.set_printoptions(suppress=True, precision=2)

print("Hasil Hitung")
print(f"Varians X: {covMatrix[0,0]}")
print(f"Varians Y: {covMatrix[1,1]}")
print(f"Kovarians XY: {covMatrix[0,1]}")
print(f"Korelasi (r): {corrValue:.2f}")
print("Covariance Matrix:")
print(covMatrix)
print("Correlation Matrix:")
print(corrMatrix)

# Visualisasi
plt.figure(figsize=(10, 6))
sns.regplot(
    x=xData,
    y=yData,
    ci=None,
    color='orange',
    scatter_kws={'s': 150, 'color': 'green'}
)

# Info tambahan di grafik
plt.title(f"Hubungan Linear (Korelasi: {corrValue:.2f})", fontsize=14)
plt.xlabel("Pendapatan (X)")
plt.ylabel("Skor Kredit (Y)")
plt.grid(True, linestyle=':', alpha=0.6)

plt.show()
