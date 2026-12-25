"""
Análise de Desempenho de Alunos
--------------------------------
Lê uma planilha (CSV) com notas e frequência, limpa os dados,
calcula médias, identifica alunos em risco e gera gráficos.

Autor: Carlos Sérgio
Tecnologias: Python, Pandas, Matplotlib
"""

import pandas as pd
import matplotlib

matplotlib.use("Agg")  # permite salvar gráficos sem abrir janela
import matplotlib.pyplot as plt


def carregar_dados(caminho: str) -> pd.DataFrame:
    """Lê o CSV e trata valores ausentes nas notas."""
    try:
        df = pd.read_csv(caminho)
    except FileNotFoundError:
        raise SystemExit(f"Arquivo não encontrado: {caminho}")

    notas = ["nota1", "nota2", "nota3"]
    # Nota ausente vira 0 apenas no cálculo da média do aluno,
    # mas registramos quantas avaliações ele fez.
    df["avaliacoes_feitas"] = df[notas].notna().sum(axis=1)
    df["media"] = df[notas].mean(axis=1, skipna=True).round(2)
    return df


def classificar_aluno(media: float, frequencia: float) -> str:
    """Classifica o aluno conforme média e frequência."""
    if media >= 7 and frequencia >= 85:
        return "Bom desempenho"
    if media >= 5 and frequencia >= 75:
        return "Atenção"
    return "Em risco"


def gerar_relatorio(df: pd.DataFrame) -> None:
    df["situacao"] = df.apply(
        lambda linha: classificar_aluno(linha["media"], linha["frequencia"]),
        axis=1,
    )

    print("=" * 60)
    print("RELATÓRIO DE DESEMPENHO")
    print("=" * 60)
    print(f"Total de alunos: {len(df)}")
    print(f"Média geral da turma: {df['media'].mean():.2f}")
    print(f"Frequência média: {df['frequencia'].mean():.1f}%")
    print()
    print("Alunos por situação:")
    print(df["situacao"].value_counts().to_string())
    print()
    print("Média por turma:")
    print(df.groupby("turma")["media"].mean().round(2).to_string())
    print()
    em_risco = df[df["situacao"] == "Em risco"].sort_values("media")
    if not em_risco.empty:
        print("Alunos em risco (intervenção prioritária):")
        print(
            em_risco[["aluno", "turma", "media", "frequencia"]].to_string(
                index=False
            )
        )


def gerar_graficos(df: pd.DataFrame) -> None:
    # Gráfico 1: distribuição das médias
    plt.figure(figsize=(8, 4))
    plt.hist(df["media"], bins=8, color="#2e7d32", edgecolor="white")
    plt.axvline(7, color="red", linestyle="--", label="Nota de corte (7,0)")
    plt.title("Distribuição das médias dos alunos")
    plt.xlabel("Média")
    plt.ylabel("Quantidade de alunos")
    plt.legend()
    plt.tight_layout()
    plt.savefig("grafico_medias.png", dpi=150)
    plt.close()

    # Gráfico 2: média x frequência, colorido por situação
    cores = {"Bom desempenho": "green", "Atenção": "orange", "Em risco": "red"}
    plt.figure(figsize=(8, 4))
    for situacao, grupo in df.groupby("situacao"):
        plt.scatter(
            grupo["frequencia"],
            grupo["media"],
            label=situacao,
            color=cores[situacao],
            s=70,
        )
    plt.title("Frequência x Média por aluno")
    plt.xlabel("Frequência (%)")
    plt.ylabel("Média")
    plt.legend()
    plt.tight_layout()
    plt.savefig("grafico_frequencia_media.png", dpi=150)
    plt.close()
    print("\nGráficos salvos: grafico_medias.png e grafico_frequencia_media.png")


if __name__ == "__main__":
    dados = carregar_dados("alunos.csv")
    gerar_relatorio(dados)
    gerar_graficos(dados)
