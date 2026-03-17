import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(r"C:\Users\58112784892\Desktop\Ciência de Dados - Gabriel Borges\Lógica da programação\Python\Análise de Vendas\vendas.csv")

df["Produto"] = df["Produto"].str.lower()

df["Quantidade"] = pd.to_numeric(df["Quantidade"], errors = "coerce")
df["Preco"] = pd.to_numeric(df["Preco"],errors = "coerce")

df["Quantidade"] = df["Quantidade"].fillna(1)
df["Preco"] = df["Preco"].fillna(0)

df["Faturamento"] = df["Quantidade"] * df["Preco"]


fat_tot = df["Faturamento"].sum()
print(f"Faturamento total: {fat_tot}")

agr = df.groupby("Produto")["Faturamento"].sum()

print(f"O produto com maior faturamento: {agr.idxmax()}")

agr.plot(kind="bar")
plt.show()
