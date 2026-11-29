from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# Configuração de caminhos
BASE_DIR = Path(__file__).resolve().parent.parent
PROCESSED_CSV = BASE_DIR / "data" / "processed" / "games_unificado.csv"
FIGURES_DIR = BASE_DIR / "docs" / "figures"


def setup_style():
    """Define o estilo estético dos gráficos."""
    sns.set_theme(style="whitegrid")
    plt.rcParams.update(
        {
            "font.size": 12,
            "axes.labelsize": 14,
            "axes.titlesize": 16,
            "xtick.labelsize": 11,
            "ytick.labelsize": 11,
            "figure.autolayout": True,
        }
    )


def gerar_grafico_jogadores_por_genero(df: pd.DataFrame):
    """Figura 1: Total de jogadores ativos acumulados por Macro-Gênero (Steam + Roblox)."""
    df_jogadores = (
        df.dropna(subset=["jogadores_ativos"])
        .groupby("macro_genero")["jogadores_ativos"]
        .sum()
        .reset_index()
        .sort_values(by="jogadores_ativos", ascending=False)
    )

    plt.figure(figsize=(12, 6))
    ax = sns.barplot(
        data=df_jogadores,
        x="jogadores_ativos",
        y="macro_genero",
        palette="Blues_r",
    )
    plt.title("Volume Total de Jogadores Ativos por Macro-Gênero (Steam & Roblox)")
    plt.xlabel("Jogadores Ativos (Escala Logarítmica)")
    plt.ylabel("Macro-Gênero")
    plt.xscale("log")

    out_path = FIGURES_DIR / "01_jogadores_por_macro_genero.png"
    plt.savefig(out_path, dpi=300)
    plt.close()
    print(f"[OK] Gerado: {out_path.name}")


def gerar_grafico_oferta_por_plataforma(df: pd.DataFrame):
    """Figura 2: Comparativo da oferta de títulos por plataforma e macro-gênero."""
    plt.figure(figsize=(14, 7))
    order = df["macro_genero"].value_counts().index

    sns.countplot(
        data=df,
        y="macro_genero",
        hue="plataforma",
        order=order,
        palette="Set2",
    )
    plt.title("Distribuição da Oferta de Títulos por Plataforma e Macro-Gênero")
    plt.xlabel("Quantidade de Jogos Catalogados")
    plt.ylabel("Macro-Gênero")
    plt.legend(title="Plataforma")

    out_path = FIGURES_DIR / "02_distribuicao_oferta_plataformas.png"
    plt.savefig(out_path, dpi=300)
    plt.close()
    print(f"[OK] Gerado: {out_path.name}")


def gerar_grafico_generos_em_alta(df: pd.DataFrame):
    """Figura 3: Proporção de jogos marcados em tendência ('em_alta') por Macro-Gênero."""
    df_alta = df[df["em_alta"] == True]
    if df_alta.empty:
        return

    df_counts = df_alta["macro_genero"].value_counts().reset_index()
    df_counts.columns = ["macro_genero", "qtd_em_alta"]

    plt.figure(figsize=(10, 5))
    sns.barplot(
        data=df_counts,
        x="qtd_em_alta",
        y="macro_genero",
        palette="Oranges_r",
    )
    plt.title("Concentração de Títulos em Ascensão/Tendência (Em Alta)")
    plt.xlabel("Quantidade de Jogos em Destaque")
    plt.ylabel("Macro-Gênero")

    out_path = FIGURES_DIR / "03_generos_em_alta.png"
    plt.savefig(out_path, dpi=300)
    plt.close()
    print(f"[OK] Gerado: {out_path.name}")


def main() -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    setup_style()

    if not PROCESSED_CSV.exists():
        print(f"Erro: Arquivo não encontrado em {PROCESSED_CSV}")
        return

    df = pd.read_csv(PROCESSED_CSV)
    print(f"Carregados {len(df)} registros de {PROCESSED_CSV.name}")

    gerar_grafico_jogadores_por_genero(df)
    gerar_grafico_oferta_por_plataforma(df)
    gerar_grafico_generos_em_alta(df)
    print("Todas as visualizações foram geradas com sucesso!")


if __name__ == "__main__":
    main()