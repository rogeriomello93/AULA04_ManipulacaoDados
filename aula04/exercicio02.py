import pandas as pd
import numpy as np

df_moveis = pd.read_csv('./aula04/planilha_moveis.csv')

print(df_moveis)

df_moveis['Total Arrecadado'] =(
    df_moveis['Vendidos']*df_moveis['Preco']
)
print(df_moveis[['Produto','Total Arrecadado']])

array1 = np.array(df_moveis['Total Arrecadado'])

media = np.mean(array1)
mediana = np.median(array1)


print(f'Media: {media:.2f}')
print(f'Mediana: {mediana:.2f}')


q1 = np.quantile(array1, 0.25)
q2 = np.quantile(array1, 0.5) # igual a mediana
q3 = np.quantile(array1, 0.75) 

print(f'Q1: {q1:.2f}')
print(f'Q2: {q2:.2f}')
print(f'Q3: {q3:.2f}')

print(df_moveis(df_moveis['Total Arrecadado'] < q1))