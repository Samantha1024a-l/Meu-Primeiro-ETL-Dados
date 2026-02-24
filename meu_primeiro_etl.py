import pandas as pd
from sqlalchemy import create_engine

# 1. Configurações (Certifique-se de que os nomes estão entre aspas)
servidor = r'LAPTOP-E3EI42KT\SQLEXPRESS01' 
banco = 'logistica'
driver = 'ODBC Driver 18 for SQL Server' # Mudamos para o 18 que vimos no seu PC

# 2. String de Conexão Robusta
# Adicionamos parâmetros para ignorar exigências de certificados de rede local
conn_str = (
    f"mssql+pyodbc://@{servidor}/{banco}?"
    f"driver={driver}&trusted_connection=yes&Encrypt=no&TrustServerCertificate=yes"
)

# 3. Criando o motor e testando
engine = create_engine(conn_str)

# 4. Extração (Ajuste o nome da tabela se necessário)
query = "SELECT * FROM Clientes"
df = pd.read_sql(query, engine)

#print("✅ Sucesso! Dados extraídos:")
#print(df.head())

# Selecionando apenas as colnas úteis
colunas_uteis = ['CodigoDoCliente', 'NomeDaEmpresa', 'NomeDoContato' , 'Pais', 'Telefone', 'Fax']
df_limpo = df[colunas_uteis] . copy ()

df_limpo ['Telefone'] = df_limpo ['Telefone']. fillna('55119999999')
df_limpo['Fax'] = df_limpo ['Fax'].fillna('55987988445')

df_Brasil = df_limpo[df_limpo['Pais'] == 'Brasil']

#print("✅ETL - fase de transformação concluida !!")
#print(df_Brasil)

# 5. Load (carga) - salvando o resultado em um arquivo csv
df_Brasil.to_csv('clientes_Brasil-limpo.csv', index = False , encoding='utf-8-sig')

print("/n arquivo salvo 'clientes_Brasil-limpo.csv' gerado com sucesso !!")




