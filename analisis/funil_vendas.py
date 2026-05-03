import pandas as pd


def carregar_dados(caminho='data/sessoes.csv'):
    df = pd.read_csv(caminho)
    return df


def analisar_funil(df):
    total    = len(df)
    clicou   = df['Produto_Clicado'].notna().sum()
    carrinho = (df['Adicionou_ao_Carrinho'] == 'Sim').sum()
    compra   = (df['Finalizou_Compra'] == 'Sim').sum()

    funil = pd.DataFrame({
        'Etapa'   : ['Visita', 'Clique no Produto', 'Adicionou ao Carrinho', 'Finalizou Compra'],
        'Usuarios': [total, clicou, carrinho, compra],
    })

    funil['Pct_Total']    = (funil['Usuarios'] / total * 100).round(1)
    funil['Pct_Anterior'] = (funil['Usuarios'] / funil['Usuarios'].shift(1) * 100).round(1)
    funil['Desistencias'] = (funil['Usuarios'].shift(1) - funil['Usuarios']).fillna(0).astype(int)

    return funil


def analisar_por_origem(df):
    origem = df.groupby('Pagina_Origem').agg(
        Total_Sessoes   =('ID_Sessao', 'count'),
        Cliques         =('Produto_Clicado', lambda x: x.notna().sum()),
        Adicionou       =('Adicionou_ao_Carrinho', lambda x: (x == 'Sim').sum()),
        Compras         =('Finalizou_Compra', lambda x: (x == 'Sim').sum()),
    ).reset_index()

    origem['Taxa_Conversao'] = (origem['Compras'] / origem['Total_Sessoes'] * 100).round(1)
    return origem.sort_values('Taxa_Conversao', ascending=False)


if __name__ == '__main__':
    df = carregar_dados()

    print("=" * 55)
    print("  FUNIL DE CONVERSÃO — PASSOS PRATAS")
    print("=" * 55)
    funil = analisar_funil(df)
    print(funil.to_string(index=False))

    print("\n" + "=" * 55)
    print("  CONVERSÃO POR CANAL DE ORIGEM")
    print("=" * 55)
    por_origem = analisar_por_origem(df)
    print(por_origem.to_string(index=False))
