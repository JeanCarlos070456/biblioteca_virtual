import streamlit as st
import dados

st.title("Biblioteca Virtual da Universidade de Brasília- Prof. Dr. Bione")
nome = st.text_input("Nome do Livro:")
ano = st.number_input("ano do livro")
categoria = st.text_input("Categorias")

if st.button('Adicionar'):
    dados.insere_dados(nome, ano, categoria)
    st.success("Livro Cadastrado")
    
livros = dados.obter_dados()
st.header("Lista de livros")
st.table(livros)