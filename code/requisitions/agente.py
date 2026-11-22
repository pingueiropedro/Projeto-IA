from functools import lru_cache
from transformers import pipeline
from requisitions.ferramentas import (
    menores_coberturas,
    maiores_coberturas,
    consultar_cobertura
)


@lru_cache(maxsize=1)
def carregar_modelo():
    return pipeline(
        "text-generation",
        model="Qwen/Qwen2.5-0.5B-Instruct",
        device=-1
    )


def executar_agente(pergunta, uf=""):
    modelo = carregar_modelo()
    pergunta = pergunta.lower().strip()

    decisao = modelo(
        [
            {
                "role": "system",
                "content": (
                    "Você classifica perguntas sobre cobertura 4G. "
                    "Responda APENAS: consultar, menores ou maiores. "
                    "REGRAS: "
                    "Se a pergunta mencionar um estado ou UF específica, "
                    "escolha consultar. "
                    "Se pedir ranking das menores coberturas, escolha menores. "
                    "Se pedir ranking das maiores coberturas, escolha maiores. "
                    "EXEMPLOS: "
                    "'Qual a cobertura de São Paulo?' = consultar. "
                    "'Qual a cobertura do RJ?' = consultar. "
                    "'Quais estados têm menor cobertura?' = menores. "
                    "'Quais estados têm melhor cobertura?' = maiores."
                )
            },
            {"role": "user", "content": pergunta}
        ],
        max_new_tokens=10,
        do_sample=False
    )

    escolha = decisao[0]["generated_text"][-1]["content"].strip().lower()

    if escolha == "menores":
        resultado = menores_coberturas.invoke({})

    elif escolha == "maiores":
        resultado = maiores_coberturas.invoke({})

    elif escolha == "consultar":
        if not uf.strip():
            return "Informe a UF para realizar a consulta."

        resultado = consultar_cobertura.invoke({
            "uf": uf.strip().upper()
        })

    else:
        return "Não foi possível identificar a ferramenta adequada."

    mensagens = [
        {
            "role": "system",
            "content": (
                "Você é um analista de dados de telecomunicações. "
                "Responda sempre em português brasileiro. "
                "Use EXCLUSIVAMENTE os dados recebidos. "
                "Não invente estados, números ou porcentagens. "
                "Não altere os valores apresentados. "
                "Se não souber responder, diga que não há dados suficientes. "
                "Sugira ações para melhorar a conectividade, quando necessário."
            )
        },
        {
            "role": "user",
            "content": (
                f"Pergunta: {pergunta}\n"
                f"Dados consultados:\n{resultado}\n\n"
                "Explique os resultados de maneira breve e clara. "
                "Não confunda maiores e menores coberturas."
            )
        }
    ]

    resposta = modelo(
        mensagens,
        max_new_tokens=180,
        do_sample=False
    )

    analise = resposta[0]["generated_text"][-1]["content"]

    return (
        f"**Ferramenta utilizada:** {escolha}\n\n"
        f"**Dados consultados:**\n\n"
        f"```\n{resultado}\n```\n\n"
        f"**Análise da IA:**\n\n{analise}"
    )

