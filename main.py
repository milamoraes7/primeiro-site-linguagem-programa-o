import streamlit as st
import pandas as pd
import plotly.express as px

# ------------------------
# Título do app
# ------------------------
st.title("Planejamento Financeiro Pessoal 💰")
st.write("Controle suas receitas e despesas com diferentes formas de pagamento.")

# ------------------------
# Entrada de dados
# ------------------------
st.header("Adicionar Receita ou Despesa")
tipo = st.selectbox("Tipo de transação:", ["Receita", "Despesa"])
descricao = st.text_input("Descrição:")
valor = st.number_input("Valor (R$):", min_value=0.0, step=0.01)
pagamento = st.selectbox("Forma de pagamento:", ["Débito", "Crédito", "Pix"])

if st.button("Adicionar"):
    if 'transacoes' not in st.session_state:
        st.session_state.transacoes = []
    st.session_state.transacoes.append({
        "Tipo": tipo,
        "Descrição": descricao,
        "Valor": valor,
        "Pagamento": pagamento
    })
    st.success(f"{tipo} adicionada com sucesso!")

# ------------------------
# Mostrar tabela de transações
# ------------------------
st.header("Resumo das Transações")
if 'transacoes' in st.session_state and st.session_state.transacoes:
    df = pd.DataFrame(st.session_state.transacoes)
    st.dataframe(df)

    # ------------------------
    # Cálculo do saldo
    # ------------------------
    receitas = df[df["Tipo"] == "Receita"]["Valor"].sum()
    despesas = df[df["Tipo"] == "Despesa"]["Valor"].sum()
    saldo = receitas - despesas

    st.subheader("Resumo Financeiro")
    st.write(f"Total de Receitas: R$ {receitas:.2f}")
    st.write(f"Total de Despesas: R$ {despesas:.2f}")
    st.write(f"Saldo Final: R$ {saldo:.2f}")

    # ------------------------
    # Gráfico de pizza por tipo de transação
    # ------------------------
    st.subheader("Distribuição de Transações por Tipo")
    fig_tipo = px.pie(df, names="Descrição", values="Valor", color="Tipo",
                      color_discrete_map={"Receita":"green", "Despesa":"red"})
    st.plotly_chart(fig_tipo)

    # ------------------------
    # Gráfico de pizza por forma de pagamento
    # -----
