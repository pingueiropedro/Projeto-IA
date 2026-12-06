# Apresentação e Argumentação - ODS 9 e ESG

O projeto Painel de Infraestrutura Digital no Brasil busca facilitar a análise das desigualdades de cobertura 4G entre as 27 unidades federativas, contribuindo para o ODS 9 e ESG.

A solução utiliza Pandas para processamento dos dados, Streamlit para visualização, FastAPI para disponibilização de serviços e Requests e BeautifulSoup para coleta de notícias.

Foi implementado um agente inteligente com Qwen2.5-0.5B-Instruct e LangChain, capaz de consultar indicadores de cobertura 4G, identificar maiores e menores coberturas e gerar análises e recomendações.

O Qwen foi escolhido por permitir execução local em CPU, considerando um computador com 8 GB de RAM. A engenharia de prompts foi utilizada para orientar a seleção das ferramentas e reduzir respostas incorretas.

O agente foi integrado ao dashboard Streamlit e testado com consultas reais ao CSV.

O projeto demonstra o ciclo de Ciência de Dados, desde a coleta e preparação até a análise e apresentação dos resultados, contribuindo para discussões sobre inclusão digital, infraestrutura e responsabilidade social (ESG).

## Insights dos dados — ODS 9 e ESG

A análise dos dados de cobertura 4G identificou o Distrito Federal (99,75%), São Paulo (99,24%) e Rio de Janeiro (99,04%) como as três unidades federativas com maiores percentuais na consulta realizada.

O dashboard permite comparar indicadores regionais e apoiar a identificação de desigualdades de infraestrutura digital, contribuindo para discussões relacionadas ao ODS 9 e à dimensão social do ESG.