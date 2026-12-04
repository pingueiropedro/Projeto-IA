# Data Summary Report — Painel de Infraestrutura Digital

## 1. Fontes de Dados

O projeto utiliza dados de cobertura móvel 4G das 27 unidades federativas brasileiras, informações geográficas das capitais e notícias sobre telecomunicações coletadas por web scraping.

As principais bases são `cobertura_estados_4g_anatel_mar2026.csv` ` e `noticias_anatel.csv`.

O projeto se inspirou nos painéis públicos da [Anatel](https://www.anatel.gov.br/paineis/acessos/banda-larga-fixa). sobre telecomunicações. Para a análise de conectividade móvel, reuni manualmente em um arquivo CSV os indicadores de cobertura 4G das 27 unidades federativas, referentes a março de 2026. Essa base alimenta o painel do projeto e permite comparar a cobertura entre as UFs e identificar desigualdades regionais de acesso à rede móvel.

## 2. Preparação e Processamento

Os dados são carregados e organizados com Pandas para visualização em gráficos, tabelas e mapas interativos no Streamlit, utilizando Folium para representação geográfica.

O FastAPI disponibiliza endpoints para consultas e processamento de informações.

## 3. Coleta de Notícias

A coleta utiliza Requests e BeautifulSoup para extrair notícias relacionadas à Anatel e ao setor de telecomunicações.

Os resultados são armazenados em CSV, permitindo sua utilização no dashboard e em futuras análises.

## 4. Processamento com LLM

Foi integrado o modelo **Qwen2.5-0.5B-Instruct**, utilizando Transformers e PyTorch para geração local de textos.

A rota `POST /processar_texto` recebe textos de 15 a 1.500 caracteres e retorna um JSON contendo texto original, tipo de análise e resultado.

O modelo foi testado localmente, sem necessidade de APIs externas durante a inferência.

## 5. Agente Inteligente e Engenharia de Prompts

Foi desenvolvido um agente de apoio à decisão utilizando Qwen, LangChain e Pandas.

O agente possui três ferramentas: consulta de cobertura por UF, identificação das cinco menores coberturas e identificação das cinco maiores coberturas.

A engenharia de prompts permite que o Qwen classifique perguntas, selecione ferramentas e gere análises e recomendações utilizando os dados consultados.

O agente foi integrado ao dashboard Streamlit, permitindo interação com o usuário.

## 6. Validação

O Pydantic valida entradas e saídas da API. O FastAPI utiliza os códigos HTTP 422, 500 e 503 para identificar entradas inválidas, falhas de geração e indisponibilidade do modelo.

Foram realizados testes funcionais do agente no Streamlit, incluindo consultas de rankings e de uma UF específica.

A conferência dos valores de cobertura com as fontes oficiais da Anatel permanece pendente.

## 7. Resultado

O projeto integra coleta de dados, preparação com Pandas, visualização interativa, API REST e inteligência artificial local.

O agente auxilia na interpretação dos indicadores de cobertura 4G e na elaboração de recomendações relacionadas à inclusão digital, contribuindo para os objetivos do ODS 9.