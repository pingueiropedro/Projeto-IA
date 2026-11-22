# Painel de Infraestrutura Digital no Brasil

**ODS 9 — Indústria, Inovação e Infraestrutura**

## 1. Escopo do Projeto

Desenvolvimento de um dashboard interativo para análise da infraestrutura de telecomunicações no Brasil, com indicadores de cobertura 4G das 27 unidades federativas, visualizações geográficas, coleta de notícias e integração com inteligência artificial local.

## 2. Problema de Negócio

As desigualdades regionais de conectividade e a complexidade dos dados de telecomunicações dificultam a interpretação das informações.

O projeto busca tornar esses dados mais acessíveis por meio de visualizações interativas e análises geradas por inteligência artificial.

## 3. Objetivos

- Analisar e comparar indicadores de cobertura 4G.
- Disponibilizar gráficos, tabelas e mapas interativos.
- Integrar Streamlit e FastAPI.
- Coletar notícias sobre telecomunicações por web scraping.
- Processar textos utilizando um LLM local.
- Implementar um agente inteligente para consultas e recomendações sobre conectividade.

## 4. Metas e Indicadores

O projeto tem como metas consolidar os dados de cobertura 4G das 27 unidades federativas, disponibilizar gráficos e mapas interativos, integrar os serviços Streamlit e FastAPI e armazenar notícias coletadas em arquivos CSV.

Também contempla a integração do modelo Qwen2.5-0.5B-Instruct, com execução local e funcionamento offline testado.

O agente inteligente deve selecionar ferramentas de consulta, recuperar informações do CSV e gerar análises fundamentadas nos dados. Seu funcionamento é avaliado por testes de consultas, rankings e respostas no Streamlit.

## 5. ODS e Público-Alvo

O projeto está alinhado ao ODS 9, contribuindo para estudos sobre infraestrutura, inovação e conectividade.

Destina-se a estudantes, empresas de telecomunicações, gestores públicos e demais interessados em inclusão digital.

## 6. Arquitetura Técnica

- **Streamlit, Pandas e Folium:** dashboard, análise e mapas.
- **FastAPI:** endpoints para capitais, cobertura estadual e processamento de textos.
- **BeautifulSoup e Requests:** web scraping de notícias, sem necessidade de Selenium.
- **Transformers e PyTorch:** execução local do Qwen2.5-0.5B-Instruct em CPU.
- **LangChain:** implementação das ferramentas utilizadas pelo agente.
- **Pydantic:** validação das entradas e respostas JSON.
- **HTTPException:** tratamento dos erros HTTP 500 e 503, com validação automática 422.
- **GitHub:** versionamento do projeto.

## 7. Integração com Inteligência Artificial

Foi implementado o modelo Qwen2.5-0.5B-Instruct, disponibilizado pelo Hugging Face, integrado à rota `POST /processar_texto`.

A API recebe textos, gera respostas estruturadas e executa o modelo localmente, com funcionamento offline testado.

Além disso, foi desenvolvido um agente inteligente com três ferramentas LangChain: consulta de cobertura por UF, identificação das cinco maiores coberturas e identificação das cinco menores coberturas.

A engenharia de prompts orienta o Qwen na seleção das ferramentas e na geração de explicações e recomendações utilizando os dados consultados.

O agente foi integrado ao Streamlit, permitindo interação direta com o usuário.

## 8. Metodologia de Ciência de Dados

O projeto contempla coleta de dados, preparação com Pandas, análise exploratória, visualização, integração com API, implementação de IA e testes funcionais.

A conferência dos indicadores com as fontes oficiais permanece necessária para garantir a confiabilidade dos resultados.

## 9. Resultados

Foi desenvolvido um dashboard integrado a serviços FastAPI e a um agente de inteligência artificial local.

O sistema permite consultar indicadores de cobertura 4G e gerar análises que auxiliam na compreensão das desigualdades de conectividade no Brasil.