import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# 写绝对路径！
df = pd.read_excel(r"C:\Users\asus\PycharmProjects\PythonProject1\7xxx铝合金成分数据集.xlsx")

print("===== df.head() =====")
print(df.head())
print("\n===== df.info() =====")
print(df.info())
print("\n===== df.describe() =====")
print(df.describe())

df_filter = df.loc[df["Ultimate tensile strength/Mpa"]>600, :]
print("\n===== 抗拉强度大于600MPa的数据 =====")
print(df_filter)

plt.rcParams["font.family"] = "SimHei"
plt.rcParams["axes.unicode_minus"] = False
plt.figure(figsize=(20, 10))

corr_data = df.select_dtypes(include=["float", "int"]).corr()
sns.heatmap(corr_data, annot=True, cmap="coolwarm", fmt=".2f")

plt.xticks(rotation=45)
plt.yticks(rotation=0)
plt.tight_layout()
plt.show()
