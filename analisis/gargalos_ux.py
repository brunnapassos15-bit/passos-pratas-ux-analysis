import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt
import os


def analisar_gargalos():
    paginas_checkout = {
        'Página do Produto'  : 0.052,
        'Adição ao Carrinho' : 0.073,
        'Cadastro / Login'   : 0.091,
        'Cálculo de Frete'   : 0.312,
        'Pagamento'          : 0.089,
        'Confirmação'        : 0.018,
    }

    df_ux = pd.DataFrame({
        'Pagina'       : list(paginas_checkout.keys()),
        'Taxa_Abandono': list(paginas_checkout.values()),
    })
    df_ux['Pct_Abandono'] = (df_ux['Taxa_Abandono'] * 100).round(1)
    df_ux['Critico']      = df_ux['Taxa_Abandono'] == df_ux['Taxa_Abandono'].max()

    return df_ux


def teste_estatistico():
    frete_ab  = [1] * 312 + [0] * 688
    outros_ab = [1] * 323 + [0] * 3677

    _, p = stats.ttest_ind(frete_ab, outros_ab)
    return p


def gerar_grafico(df_ux):
    os.makedirs('data', exist_ok=True)

    cores = ['#a32d2d' if c else '#b5714a' for c in df_ux['Critico']]

    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.bar(df_ux['Pagina'], df_ux['Pct_Abandono'], color=cores, edgecolor='none')

    for bar, val in zip(bars, df_ux['Pct_Abandono']):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.5,
                f'{val}%', ha='center', va='bottom', fontsize=10)

    ax.set_title('Taxa de Abandono por Etapa do Checkout — Passos Pratas', fontsize=13)
    ax.set_ylabel('Taxa de Abandono (%)')
    ax.set_xlabel('Etapa')
    ax.set_ylim(0, 38)
    plt.xticks(rotation=15, ha='right')
    plt.tight_layout()
    plt.savefig('data/gargalos_ux.png', dpi=150)
    print("Gráfico salvo em data/gargalos_ux.png")
    plt.show()


if __name__ == '__main__':
    df_ux = analisar_gargalos()
    p_value = teste_estatistico()

    print("=" * 55)
    print("  ANÁLISE DE GARGALOS UX — PASSOS PRATAS")
    print("=" * 55)
    print(df_ux[['Pagina', 'Pct_Abandono', 'Critico']].to_string(index=False))

    print(f"\nTeste t de Student — p-value: {p_value:.6f}")
    if p_value < 0.05:
        print("Resultado: diferença ESTATISTICAMENTE SIGNIFICATIVA (p < 0.05)")
        print("Conclusão: 'Cálculo de Frete' é o principal gargalo de UX.")

    gerar_grafico(df_ux)
