import pandas as pd
import numpy as np
from sqlalchemy import create_engine

host = 'localhost' #127.0.0.1
user = 'root'
password =''
database = 'bd_aula14_out2026'
engine = create_engine(
    f'mysql+pymysql://{user}:{password}@{host}/{database}'
)

q1 = "SELECT * from materiais_construcao"

df_materiais = pd.read_sql(q1, engine)
print(df_materiais)


q2 = """
SELECT produto, preco from materiais_construcao;
"""

df_materiais = pd.read_sql(q2,engine)
print(df_materiais)


q3 = """
select * from materiais_construcao
where categoria = "cimento";
"""

df_materiais = pd.read_sql(q3,engine)
print(df_materiais)

q4 = """
select * from materiais_construcao
where preco > 200;
"""

df_materiais = pd.read_sql(q4,engine)
print(df_materiais)


q5 = """
select * from materiais_construcao
where quantidade_vendida > 3000 and categoria = "cimento";  
"""

df_materiais = pd.read_sql(q5,engine)
print(df_materiais)


q6 = """
select * from materiais_construcao
where fornecedor = "votoran" or fornecedor = "local";  
"""
df_materiais = pd.read_sql(q6,engine)
print(df_materiais)