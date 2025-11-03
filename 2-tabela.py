import sqlite3

# 1-conectar ao banco de dados:
conexao = sqlite3.connect ('titulo.db')

# 2-criando o cursor

cursor = conexao.cursor()

# 3- Criando a  tabela:

cursor.execute (
    """
         CREATE TABLE livros(
             id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
             nome TEXT NOT NULL,
             ano INTEGER NOT NULL,
             categoria INTEGER NOT NULL
             emprestado INTEGER NOT NULL
         );
    """
)

# 4- Fechar conexão

conexao.close()
print ("Tabela foi  crianda com sucesso")