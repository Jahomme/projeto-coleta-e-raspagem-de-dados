from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import pandas as pd
import seaborn as sns

# Configuração de caminhos
BASE_DIR = Path(__file__).resolve().parent.parent
PROCESSED_CSV = BASE_DIR / "data" / "processed" / "games_unificado.csv"
FIGURES_DIR = BASE_DIR / "docs" / "figures"

PLATFORM_DISPLAY_NAMES = {
    "steam": "Steam",
    "roblox": "Roblox",
    "gog": "GOG",
    "itchio": "Itch.io",
}


def setup_style() -> None:
    """Define o estilo estético dos gráficos."""
    sns.set_theme(style="whitegrid")
    plt.rcParams.update(
        {
            "font.size": 12,
            "axes.labelsize": 13,
            "axes.titlesize": 15,
            "xtick.labelsize": 11,
            "ytick.labelsize": 11,
            "figure.autolayout": True,
        }
    )


def formatar_numero(valor: float) -> str:
    """Formata contagens grandes de forma compacta em português (ex.: 4,40M, 238,2k)."""
    if valor >= 1_000_000:
        return f"{valor / 1_000_000:.2f}M".replace(".", ",")
    if valor >= 1_000:
        return f"{valor / 1_000:.1f}k".replace(".", ",")
    return f"{int(round(valor))}"


def formatar_milhar_pt(valor: int) -> str:
    """Formata inteiro com separador de milhar por ponto (ex.: 6.657)."""
    return f"{valor:,}".replace(",", ".")


def formatar_nome_plataforma(plataforma: str) -> str:
    """Retorna o nome legível da plataforma."""
    return PLATFORM_DISPLAY_NAMES.get(str(plataforma).lower(), str(plataforma).capitalize())


def gerar_grafico_jogadores_por_genero(df: pd.DataFrame) -> None:
    """Figura 1: Total de jogadores ativos acumulados por Macro-Gênero (Steam + Roblox)."""
    df_jogadores = (
        df.dropna(subset=["jogadores_ativos"])
        .groupby("macro_genero")["jogadores_ativos"]
        .sum()
        .reset_index()
        .sort_values(by="jogadores_ativos", ascending=False)
    )

    plt.figure(figsize=(12, 6.5))
    ax = sns.barplot(
        data=df_jogadores,
        x="jogadores_ativos",
        y="macro_genero",
        hue="macro_genero",
        palette="Blues_r",
        legend=False,
    )
    ax.set_xscale("log")

    max_val = df_jogadores["jogadores_ativos"].max()
    ax.set_xlim(right=max_val * 2.8)

    for patch in ax.patches:
        width = patch.get_width()
        if width > 0:
            y_center = patch.get_y() + patch.get_height() / 2
            ax.text(
                width * 1.12,
                y_center,
                formatar_numero(width),
                va="center",
                ha="left",
                fontsize=10,
                fontweight="bold",
                color="#1f2937",
            )

    plt.title("Volume Total de Jogadores Ativos por Macro-Gênero (Steam & Roblox)")
    plt.xlabel("Jogadores Ativos (Escala Logarítmica)")
    plt.ylabel("Macro-Gênero")

    out_path = FIGURES_DIR / "01_jogadores_por_macro_genero.png"
    plt.savefig(out_path, dpi=300)
    plt.close()
    print(f"[OK] Gerado: {out_path.name}")


def gerar_grafico_oferta_por_plataforma(df: pd.DataFrame) -> None:
    """Figura 2: Distribuição percentual (%) da oferta de títulos dentro de cada plataforma."""
    totais_plataforma = df["plataforma"].value_counts()

    # Garante matriz completa (plataforma x macro_genero) para alinhar barras
    tabela = (
        df.groupby(["plataforma", "macro_genero"])
        .size()
        .unstack(fill_value=0)
        .stack()
        .reset_index(name="qtd")
    )
    tabela["total_plataforma"] = tabela["plataforma"].map(totais_plataforma)
    tabela["percentual"] = (tabela["qtd"] / tabela["total_plataforma"]) * 100

    # Ordena macro-gêneros pela participação percentual média entre as plataformas
    order = (
        tabela.groupby("macro_genero")["percentual"]
        .mean()
        .sort_values(ascending=False)
        .index
    )

    ordem_plataformas = totais_plataforma.index.tolist()
    mapa_legenda = {
        plat: f"{formatar_nome_plataforma(plat)} (n={formatar_milhar_pt(int(totais_plataforma[plat]))})"
        for plat in ordem_plataformas
    }
    tabela["plataforma_label"] = tabela["plataforma"].map(mapa_legenda)
    hue_order = [mapa_legenda[plat] for plat in ordem_plataformas]

    plt.figure(figsize=(14, 7.5))
    ax = sns.barplot(
        data=tabela,
        x="percentual",
        y="macro_genero",
        hue="plataforma_label",
        order=order,
        hue_order=hue_order,
        palette="Set2",
    )
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:.0f}%"))

    plt.title("Distribuição Percentual da Oferta de Títulos por Plataforma e Macro-Gênero")
    plt.xlabel("Participação no Catálogo da Plataforma (%)")
    plt.ylabel("Macro-Gênero")
    plt.legend(title="Plataforma (Tamanho da Amostra)", loc="lower right")

    out_path = FIGURES_DIR / "02_distribuicao_oferta_plataformas.png"
    plt.savefig(out_path, dpi=300)
    plt.close()
    print(f"[OK] Gerado: {out_path.name}")


def gerar_grafico_generos_em_alta(df: pd.DataFrame) -> None:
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
        hue="macro_genero",
        palette="Oranges_r",
        legend=False,
    )
    plt.title("Concentração de Títulos em Ascensão/Tendência (Em Alta)")
    plt.xlabel("Quantidade de Jogos em Destaque")
    plt.ylabel("Macro-Gênero")

    out_path = FIGURES_DIR / "03_generos_em_alta.png"
    plt.savefig(out_path, dpi=300)
    plt.close()
    print(f"[OK] Gerado: {out_path.name}")


def gerar_grafico_jogadores_por_plataforma(df: pd.DataFrame) -> None:
    """Figura 4: Volume de jogadores ativos por Plataforma (Steam vs. Roblox) e Macro-Gênero."""
    df_valid = df.dropna(subset=["jogadores_ativos"]).copy()
    if df_valid.empty:
        return

    # Matriz completa (plataforma x macro_genero) somando jogadores ativos
    tabela = (
        df_valid.groupby(["plataforma", "macro_genero"])["jogadores_ativos"]
        .sum()
        .unstack(fill_value=0)
        .stack()
        .reset_index(name="jogadores_ativos")
    )

    # Ordena macro-gêneros pelo total acumulado de jogadores (mesma ordem da Figura 1)
    order = (
        df_valid.groupby("macro_genero")["jogadores_ativos"]
        .sum()
        .sort_values(ascending=False)
        .index
    )

    totais_jogadores = (
        df_valid.groupby("plataforma")["jogadores_ativos"]
        .sum()
        .sort_values(ascending=False)
    )
    ordem_plataformas = totais_jogadores.index.tolist()
    mapa_legenda = {
        plat: f"{formatar_nome_plataforma(plat)} ({formatar_numero(totais_jogadores[plat])} jogadores)"
        for plat in ordem_plataformas
    }
    tabela["plataforma_label"] = tabela["plataforma"].map(mapa_legenda)
    hue_order = [mapa_legenda[plat] for plat in ordem_plataformas]

    plt.figure(figsize=(14, 8))
    ax = sns.barplot(
        data=tabela,
        x="jogadores_ativos",
        y="macro_genero",
        hue="plataforma_label",
        order=order,
        hue_order=hue_order,
        palette=["#2b6cb0", "#e67e22"],
    )

    max_val = tabela["jogadores_ativos"].max()
    ax.set_xlim(right=max_val * 1.18)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: formatar_numero(x) if x > 0 else "0"))

    for patch in ax.patches:
        width = patch.get_width()
        if width > 0:
            y_center = patch.get_y() + patch.get_height() / 2
            ax.text(
                width + max_val * 0.012,
                y_center,
                formatar_numero(width),
                va="center",
                ha="left",
                fontsize=9,
                color="#1f2937",
            )

    plt.title("Volume de Jogadores Ativos por Plataforma e Macro-Gênero (Steam vs. Roblox)")
    plt.xlabel("Jogadores Ativos Acumulados")
    plt.ylabel("Macro-Gênero")
    plt.legend(title="Plataforma (Total na Amostra)", loc="lower right")

    out_path = FIGURES_DIR / "04_jogadores_por_plataforma_e_genero.png"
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
    gerar_grafico_jogadores_por_plataforma(df)
    print("Todas as visualizações foram geradas com sucesso!")


if __name__ == "__main__":
    main()
