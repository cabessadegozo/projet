
import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("base varejo.csv", sep=";")
# print(df["CL_GENERO"].value_counts())conta todos os valores.

# Remover colunas totalmente vazias
df = df.dropna(axis=1, how="all")

# Tratar categorias ausentes ou inválidas
df["PR_CAT"] = df["PR_CAT"].fillna("Sem Categoria")
df["PR_CAT"] = df["PR_CAT"].str.strip().replace("#N/D", "Sem Categoria")

#  Remove duplicatas completas que é tao importante para a limpeza
df = df.drop_duplicates().copy()

# Converter a data
df["DATA"] = pd.to_datetime(
    df["DATA"], format="%d/%m/%Y", errors="coerce"
)

#sempre salvar a base depois que terminar de limpar
df.to_csv("resultados/varejo_limpo.csv", index=False, encoding="utf-8-sig")

#analisando e gerando o grafico

filhos = df["CL_FHL"]
print(filhos.mean())
print(filhos.median())
print(filhos.mode().iloc[0])
print(filhos.quantile([0.25, 0.50, 0.75]))

#compra por genero
compras = df.drop_duplicates(subset="CO_ID")
compras_por_genero = compras.groupby("CL_GENERO")["CO_ID"].nunique()

#itens por categoria
itens_por_categoria = df.groupby("PR_CAT").size()

#matploit

compras_por_genero.plot(kind="bar")
plt.title("Compras únicas por gênero")
plt.tight_layout()
plt.savefig("resultados/compras_por_genero.png")

print(df)
plt.show()