import pandas as pd

caminho_principal = r'\\cet-020059\DES_Dados\Dados\CS_96310025326-22_Sinistros2012-2021\Sinistros_2012-2021.xlsx'
caminho_join1 = r'\\cet-020059\DES_Dados\Dados\CS_96310025326-22_Sinistros2012-2021\VE_TodosAnos.xlsx'
caminho_join2 = r'\\cet-020059\DES_Dados\Dados\CS_96310025326-22_Sinistros2012-2021\VI_TodosAnos.xlsx'

# Carregar os arquivos
try:
    df1 = pd.read_excel(caminho_principal)
    df2 = pd.read_excel(caminho_join1)
    df3 = pd.read_excel(caminho_join2)
    
    print("Arquivos carregados com sucesso.")
    
    # 'how' pode ser 'left', 'inner', 'outer', 'right'
    resultado_1_2 = pd.merge(df1[['id_acidente']], df2, on='id_acidente', how='inner')
    resultado_1_3 = pd.merge(df1[['id_acidente']], df3, on='id_acidente', how='inner')
    
    print("Resultado Sinistros_2012-2021 + VE_TodosAnos:")
    print(resultado_1_2.head())
    
    print("\nResultado Sinistros_2012-2021 + VI_TodosAnos:")
    print(resultado_1_3.head())
    
    resultado_1_2.to_excel('VE_TodosAnos_Sinistros_2012-2021.xlsx', index=False)
    resultado_1_3.to_excel('VI_TodosAnos_Sinistros_2012-2021.xlsx', index=False)
    
except FileNotFoundError as e:
    print(f"Erro: Arquivo não encontrado. Verifique o caminho. Detalhes: {e}")
except Exception as e:
    print(f"Ocorreu um erro: {e}")