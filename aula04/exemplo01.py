from sqlalchemy import create_engine , text 

# variaveis de conexão
host = 'localhost'
user = 'root'
passaword = ''
database = 'exemplo_vendas_aula1'

engine = create_engine(f'mysql+pymysql://{user}:{passaword}@{host}/{database}')

query = 'SELECT * FROM VENDAS'
#Estabelecendo uma conexão:

with engine.connect() as conexao:
    resultados = conexao.execute(text(query))

# print(resultados)

for item in resultados:
    print(f'produto {item[0]},data da venda: {item[1]},Categoria: {item[2]},loja: {item[3]},valor:{item[4]}')