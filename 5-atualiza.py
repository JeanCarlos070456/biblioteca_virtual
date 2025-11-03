import sqlite3

#1- conectando ao bd

conexao = sqlite3.connect('titulo.db')
cursor = conexao.cursor()

#atualizando dados
id = 2
cursor.execute (
    
    """
        UPDATE livros SET categoria= ?
        WHERE id = ?
        
    """,
    ("adulto", id)
)

conexao.commit()

print ("Dados atualizados")

