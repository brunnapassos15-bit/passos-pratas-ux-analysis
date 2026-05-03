# Passos Pratas — Análise UX & Comportamento do Cliente

Projeto de análise de dados focado em UX e comportamento do cliente para um e-commerce de joias em Prata 925.
Desenvolvido como projeto de portfólio do curso de Análise e Desenvolvimento de Sistemas.

---

## Objetivo

Identificar gargalos no funil de conversão do site e propor melhorias de UX/UI com base em dados simulados de 1.000 sessões de navegação.

## Estrutura do projeto

```
passos-pratas-ux-analysis/
├── data/
│   └── gerar_dataset.py       # Geração do dataset simulado
├── analysis/
│   ├── funil_vendas.py        # Análise do funil de conversão
│   └── gargalos_ux.py         # Identificação de gargalos + gráfico
├── requirements.txt
└── README.md
```

## Tecnologias

- Python 3.x
- Pandas
- NumPy
- SciPy
- Matplotlib

## Como rodar

```bash
# 1. Clone o repositório
git clone https://github.com/seu-usuario/passos-pratas-ux-analysis.git
cd passos-pratas-ux-analysis

# 2. Crie e ative o ambiente virtual
python -m venv venv
source venv/bin/activate      # Mac/Linux
venv\Scripts\activate         # Windows

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Gere o dataset
python data/gerar_dataset.py

# 5. Rode as análises
python analysis/funil_vendas.py
python analysis/gargalos_ux.py
```

## Principais resultados

| Etapa             | Usuários | % do Total |
|-------------------|----------|------------|
| Visita            | 1.000    | 100%       |
| Clique no Produto | 632      | 63,2%      |
| Carrinho          | 285      | 28,5%      |
| Compra            | 94       | 9,4%       |

A página de **Cálculo de Frete** concentra **31,2%** de taxa de abandono — resultado validado com teste t de Student (p < 0.001).

## Sugestões de melhoria UX

1. Banner de frete grátis progressivo no carrinho
2. Checkout em página única
3. Cálculo de frete antecipado na página do produto

---

Projeto desenvolvido para fins acadêmicos e de portfólio.
