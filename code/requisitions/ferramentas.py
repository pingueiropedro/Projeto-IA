from pathlib import Path
import pandas as pd 
from langchain_core.tools import tool

raiz = Path(__file__).resolve().parents[2]

df = pd.read_csv(
    raiz / "data/raw/cobertura_estados_4g_anatel_mar2026.csv"
)

@tool
def menores_coberturas() -> str:
    'Retorna as 5 unidades federativas com menor cobertura 4G'
    menores = df.nsmallest(5, 'cobertura')

    return menores[
        ['estado', 'cobertura']
    ].to_string(index=False)

if __name__ == "__main__":
    print(menores_coberturas.invoke({}))

@tool
def maiores_coberturas() -> str:
    'Retorna as 5 unidades federativas com maior cobertura 4G'
    maiores = df.nlargest(5, 'cobertura')

    return maiores[
        ['estado', 'cobertura']
    ].to_string(index=False)



@tool
def consultar_cobertura(uf: str) -> str:
    'Consulta cobertura 4G de uma UF pela sigla. Ex: SP / RJ'

    resultado = df[df['uf'] == uf.upper()]

    if resultado.empty:
        return "UF não encontrada."

    estado = resultado.iloc[0]["estado"]
    cobertura = resultado.iloc[0]["cobertura"]

    return f"{estado}: {cobertura}% de cobertura 4G."
