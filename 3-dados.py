import sqlite3

# conexão com o banco
conexao = sqlite3.connect('titulo.db')
cursor = conexao.cursor()

#Inserindo dados:
cursor.execute(
    """
      INSERT INTO livros(nome,ano,categoria)
      VALUES ('O universo em uma casca de noz',2009, 'Ciência' )
    """
)

conexao.commit()
conexao.close()
print ("Dados inseridos na tabela")
