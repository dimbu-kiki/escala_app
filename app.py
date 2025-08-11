import streamlit as st
import pandas as pd
from processadores.excel_handler import processar_planilha

st.set_page_config(page_title="Escala da Coordenação", layout="wide")

st.title("📅 Escala da Coordenação")

# Login simples usando CSV
def autenticar_usuario(email, senha):
    df = pd.read_csv("usuarios.csv")
    usuario = df.loc[(df['email'] == email) & (df['senha'] == senha)]
    if not usuario.empty:
        return usuario.iloc[0]['tipo'], usuario.iloc[0]['nome']
    else:
        return None, None

with st.form("login_form"):
    email = st.text_input("E-mail")
    senha = st.text_input("Senha", type="password")
    submitted = st.form_submit_button("Entrar")

if submitted:
    tipo, nome = autenticar_usuario(email, senha)
    if tipo:
        st.success(f"Bem-vindo(a), {nome} ({tipo})!")
        st.session_state['usuario'] = {
            "nome": nome,
            "email": email,
            "tipo": tipo
        }

        # Upload do arquivo Excel
        uploaded_file = st.file_uploader("Faça upload da escala (Excel)", type=["xlsx"])
        if uploaded_file:
            st.success("Arquivo enviado com sucesso!")
            df_exibicao = processar_planilha(uploaded_file, tipo, email)
            st.dataframe(df_exibicao)
    else:
        st.error("Usuário ou senha incorretos.")