# 📊 Livraria Sales Analysis

Projeto de **Análise de Dados em Python** que simula o cenário de vendas de uma livraria.
O objetivo é realizar **análise exploratória de dados (EDA)**, gerar **métricas de negócio** e criar um **dashboard visual** para interpretação dos resultados.

---

# 📌 Project Overview

Este projeto realiza:

* geração de um dataset simulado de vendas
* análise exploratória de dados
* cálculo de métricas de negócio
* visualização de dados em formato de dashboard

O dashboard gerado apresenta insights sobre o desempenho de vendas da livraria.

---

# 🛠 Tech Stack

* Python
* Pandas
* NumPy
* Matplotlib

---

# 📂 Project Structure

```text
dados-com-pandas/
│
├── data/
│   └── vendas_livraria.csv
│
├── output/
│   └── dashboard_livraria.png
│
├── src/
│   └── analise_de_vendas.py
│
├── requirements.txt
└── README.md
```

---

# 📊 Dashboard

O script gera automaticamente um dashboard contendo:

* Revenue by Category
* Sales Ranking by Seller
* Sales Distribution by Region
* Monthly Revenue Trend
* Average Ticket per Seller
* High Value Sales (> R$200)

Dashboard example:

![Dashboard](output/dashboard_livraria.png)

---

# ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/everton65/livraria-sales-analysis.git
```

Enter the project directory:

```bash
cd dados-com-pandas
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# ▶️ Running the Project

Execute the analysis script:

```bash
python src/analise_de_vendas.py
```

The script will:

1. Generate the dataset
2. Perform data analysis
3. Create the dashboard

The output will be saved at:

```
output/dashboard_livraria.png
```

---

# 📈 Business Insights Generated

The analysis provides insights such as:

* best performing sales categories
* top performing sellers
* monthly sales trends
* regions with highest revenue
* high-value sales patterns

---

# 📚 Skills Demonstrated

* Data Analysis with Pandas
* Data Visualization with Matplotlib
* Exploratory Data Analysis (EDA)
* Business Metrics Analysis
* Data Project Organization

---

# 🚀 Future Improvements

Possible improvements for this project:

* interactive dashboards with **Plotly or Streamlit**
* use real-world datasets
* build automated reports
* deploy dashboards as web applications

---

💡 This project was developed as part of a **Data Analytics portfolio**.
