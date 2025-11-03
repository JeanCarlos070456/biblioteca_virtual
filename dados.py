import sqlite3

# 1- conectar no banco
def conecta_db():
    conexao = sqlite3.connect('titulo.db')
    return conexao

# 2- inserir dados(nome, ano, categoria):
def insere_dados(nome, ano, categoria):
    conexao = conecta_db()
    cursor = conexao.cursor()
    cursor.execute(
    """
      INSERT INTO livros(nome,ano,categoria)
      VALUES (?, ?,? )
    """, (nome, ano, categoria)
)

    conexao.commit()
    conexao.close()
    
# 3- listagem de dados
def obter_dados():
    conexao = conecta_db()
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM livros")
    dados = cursor.fetchall()
    cursor.close ()
    return dados
print ("Dados concluídos")