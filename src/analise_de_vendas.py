# ── IMPORTAÇÕES ─────────────────────────────────────

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
from pathlib import Path

print("Bibliotecas importadas com sucesso!")

# ── CAMINHOS DO PROJETO ─────────────────────────────

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "vendas_livraria.csv"
OUTPUT_PATH = BASE_DIR / "output" / "dashboard_livraria.png"

# ── CONFIGURAÇÕES VISUAIS ───────────────────────────

plt.rcParams['figure.figsize'] = (10, 5)
plt.rcParams['axes.spines.top'] = False
plt.rcParams['axes.spines.right'] = False

# ── CRIAÇÃO DO DATASET ──────────────────────────────

np.random.seed(42)

produtos = {
    "Dom Casmurro": ("Literatura", 35.90),
    "O Pequeno Príncipe": ("Infantil", 29.90),
    "Sapiens": ("Ciências", 54.90),
    "Python para Dados": ("Tecnologia", 89.90),
    "Clean Code": ("Tecnologia", 95.00),
    "Harry Potter Vol.1": ("Fantasia", 49.90),
    "Atomic Habits": ("Autoajuda", 44.90),
    "A Arte da Guerra": ("Filosofia", 32.00),
    "Cosmos": ("Ciências", 62.50),
    "Cem Anos de Solidão": ("Literatura", 39.90),
}

vendedores = ["Ana Lima", "Carlos Mendes", "Bruno Costa", "Fernanda Rocha"]
regioes = ["Sudeste", "Sul", "Nordeste", "Norte", "Centro-Oeste"]

datas = pd.date_range("2024-01-01", "2024-06-30", periods=50)

nomes_prod = np.random.choice(list(produtos.keys()), 50)

dados = {
    "id_venda": range(1, 51),
    "data": datas.strftime("%Y-%m-%d"),
    "produto": nomes_prod,
    "categoria": [produtos[p][0] for p in nomes_prod],
    "quantidade": np.random.randint(1, 6, 50),
    "preco_unit": [produtos[p][1] for p in nomes_prod],
    "vendedor": np.random.choice(vendedores, 50),
    "regiao": np.random.choice(regioes, 50),
}

df = pd.DataFrame(dados)

df["total_venda"] = df["quantidade"] * df["preco_unit"]

# salva dataset
df.to_csv(DATA_PATH, index=False)

print(f"Dataset criado! Shape: {df.shape}")

# ── EXPLORAÇÃO INICIAL ──────────────────────────────

df = pd.read_csv(DATA_PATH)

print("═" * 40)
print("INFORMAÇÕES DO DATASET")
print("═" * 40)

print(df.info())
print("\nValores nulos:")
print(df.isnull().sum())

print("\nEstatísticas:")
print(df[["quantidade","preco_unit","total_venda"]].describe())

# ── PRÉ PROCESSAMENTO ───────────────────────────────

df["data"] = pd.to_datetime(df["data"])
df["mes"] = df["data"].dt.month

# ── ANÁLISES ────────────────────────────────────────

total = df["total_venda"].sum()
print(f"\nFaturamento total: R${total:,.2f}")

cat_fat = df.groupby("categoria")["total_venda"].sum().sort_values(ascending=False)

vend_rank = df.groupby("vendedor")["total_venda"].sum().sort_values(ascending=False)

ticket_medio = df.groupby("vendedor")["total_venda"].mean().sort_values(ascending=False)

fat_mes = df.groupby("mes")["total_venda"].sum()

vendas_altas = df[df["total_venda"] > 200]
cat_altas = vendas_altas.groupby("categoria")["total_venda"].count()

# ── TRATAMENTO DE NULOS (DESAFIO) ───────────────────

df_null = df.copy()

for _ in range(5):
    df_null.loc[len(df_null)] = [None] * len(df_null.columns)

print("\nValores nulos após inserção:")
print(df_null.isnull().sum())

df_null = df_null.dropna()

# ── DASHBOARD ───────────────────────────────────────

fig, axes = plt.subplots(2, 3, figsize=(18,10))
fig.suptitle("Dashboard - Análise de Vendas da Livraria", fontsize=16)

# faturamento categoria
axes[0,0].barh(cat_fat.index, cat_fat.values)
axes[0,0].set_title("Faturamento por Categoria")

# ranking vendedores
axes[0,1].bar(vend_rank.index, vend_rank.values)
axes[0,1].set_title("Ranking Vendedores")
axes[0,1].tick_params(axis="x", rotation=20)

# regiões
reg_total = df.groupby("regiao")["total_venda"].sum()
axes[0,2].pie(reg_total, labels=reg_total.index, autopct="%1.1f%%")
axes[0,2].set_title("Participação por Região")

# faturamento mês
axes[1,0].plot(fat_mes.index, fat_mes.values, marker="o")
axes[1,0].set_title("Faturamento por Mês")

# ticket médio
axes[1,1].bar(ticket_medio.index, ticket_medio.values)
axes[1,1].set_title("Ticket Médio por Vendedor")
axes[1,1].tick_params(axis="x", rotation=20)

# vendas altas
axes[1,2].bar(cat_altas.index, cat_altas.values)
axes[1,2].set_title("Categorias com vendas > R$200")
axes[1,2].tick_params(axis="x", rotation=20)

plt.tight_layout()

# salva dashboard
plt.savefig(OUTPUT_PATH, dpi=300)

plt.show()

print(f"Dashboard salvo em {OUTPUT_PATH}")