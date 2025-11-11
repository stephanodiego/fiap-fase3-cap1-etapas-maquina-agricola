
import pandas as pd
import oracledb

# Conexão com o Oracle Cloud da FIAP
try:
    connection = oracledb.connect(
        user="RM566890",
        password="291287",
        dsn="oracle.fiap.com.br:1521/ORCL"
    )
    print("Conexão bem-sucedida ao Oracle Database!")
except Exception as e:
    print("Erro na conexão:", e)

# Leitura do CSV de sensores
df = pd.read_csv("../dados/sensores_fase2.csv")
print("\nPré-visualização dos dados:")
print(df.head())

# Simulação de importação: exibindo estatísticas
print("\nEstatísticas gerais:")
print(df.describe())

# Encerrando conexão
try:
    connection.close()
    print("\nConexão encerrada com sucesso.")
except:
    pass
