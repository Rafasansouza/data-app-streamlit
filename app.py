import streamlit as st

st.markdown("# Hello World")

salario_pos = {
    "junior": 4000,
    "pleno": 7500,
    "senior": 11000
}

botao_pos = st.selectbox("Senioridade", options=salario_pos.keys())

salario = salario_pos[select_box_posicao]

st.markdown(f)