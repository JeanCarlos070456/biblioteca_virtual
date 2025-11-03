import sqlite3

#1- conectando ao bd

conexao = sqlite3.connect('titulo.db')
cursor = conexao.cursor()

# 2- exclusão de dados
id = (1, 2)
cursor.execute(
    
    """
     DELETE FROM livros
     WHERE ID in (?, ?)
    
    """,
    id
)

conexao.commit()

print("Dados excluídos com sucesso")