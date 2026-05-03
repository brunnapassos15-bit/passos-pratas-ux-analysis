import pandas as pd
import numpy as np
import os

np.random.seed(42)
n = 1000

paginas = ['Instagram', 'Google', 'Facebook', 'Direto', 'Pinterest']
produtos = [
    'Anel V', 'Colar Coração', 'Corrente Masculina',
    'Brinco Argola', 'Pulseira Slim', 'Anel Solitário'
]

clicou_mask = np.random.rand(n) < 0.632

df = pd.DataFrame({
    'ID_Sessao'            : [f'S{i:04d}' for i in range(1, n + 1)],
    'Pagina_Origem'        : np.random.choice(paginas, n, p=[0.38, 0.28, 0.18, 0.10, 0.06]),
    'Tempo_na_Pagina'      : np.round(np.random.exponential(180, n).clip(5, 900), 1),
    'Produto_Clicado'      : np.where(clicou_mask, np.random.choice(produtos, n), None),
    'Adicionou_ao_Carrinho': np.where(np.random.rand(n) < 0.285, 'Sim', 'Não'),
    'Finalizou_Compra'     : np.where(np.random.rand(n) < 0.094, 'Sim', 'Não'),
})

os.makedirs('data', exist_ok=True)
df.to_csv('data/sessoes.csv', index=False)

print("Dataset gerado com sucesso!")
print(f"Shape: {df.shape}")
print(f"\nPrimeiras 5 linhas:")
print(df.head().to_string(index=False))
print(f"\nDistribuição por origem:")
print(df['Pagina_Origem'].value_counts())
