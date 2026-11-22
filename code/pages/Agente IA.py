import streamlit as st
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from requisitions.agente import executar_agente

st.title("Assistente Inteligente de Cobertura 4G")
st.badge('A resposta pode levar um pouco a mais de tempo desejado!')
st.divider()
pergunta = st.text_input("Faça sua pergunta:")
uf = st.text_input("UF (opcional, exemplo: SP):")

if st.button("Analisar"):
    if pergunta.strip():
        with st.spinner("Analisando..."):
            resposta = executar_agente(pergunta, uf)
            st.markdown(resposta)
    else:
        st.warning("Digite uma pergunta.")