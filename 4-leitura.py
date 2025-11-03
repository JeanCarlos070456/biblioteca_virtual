import sqlite3

#ConectaNDO AO bd
conexao = sqlite3.connect('titulo.db')
cursor = conexao.cursor()

#2 - Leitura de dados
dados = cursor.execute("SELECT * FROM livros")

print (dados.fetchall())