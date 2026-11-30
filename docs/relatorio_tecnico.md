# Relatório Técnico — Mapeamento Multiplataforma de Gêneros de Jogos Digitais

**Disciplina:** IMD1152 – Coleta e Raspagem de Dados (IMD / UFRN)  
**Docente:** Profa. Dra. Francimaria Nascimento  
**Autores:** Fábio Félix Rodrigues, Vitor Gabriel Queiroz da Costa, Kauê Rebouças de Araujo, Jadilson Igor de Campos Lopes, Victor Emanuel Oliveira Silva  
**Ano:** 2026
**Documentos:** https://drive.google.com/drive/folders/1frHKnbDw6wpGj_3xM11QMm7Ndlvlj8-u?usp=sharing

---

## 1. Definição do Problema

### 1.1 Contexto e Motivação
A indústria de jogos digitais é dividida em plataformas heterogêneas (Steam, GOG, Roblox, Itch.io), cada uma com nomenclaturas e categorias próprias. A ausência de uma taxonomia unificada dificulta comparações diretas de mercado.

### 1.2 Perguntas de Pesquisa
1. **Concentração de Consumo:** Quais gêneros concentram o maior volume absoluto de jogadores ativos?
2. **Divergência Oferta vs. Demanda:** Há disparidade entre a oferta de títulos independentes (Itch.io/GOG) e a demanda de jogadores (Steam/Roblox)?
3. **Gêneros em Ascensão:** Quais subgêneros apresentam forte tendência de crescimento (*trending*)?

---

## 2. Fontes e Métodos de Coleta

| Plataforma | Método | Formato | Metadados Principais Extraídos |
| :--- | :--- | :--- | :--- |
| **Steam** | API REST (SteamSpy + Steam Web API) | JSON | Jogadores simultâneos, tags, preços, avaliações |
| **Roblox** | API REST Pública | JSON | Jogadores ativos (`playing`), visitas, gêneros L1/L2 |
| **GOG** | Catálogo JSON Paginado | JSON | Títulos, tags de gênero, recursos, notas de avaliação |
| **Itch.io** | Web Scraping HTML (BeautifulSoup) | HTML/DOM | Nome, tag/subgênero, autor, preço |

---

## 3. Considerações Éticas e Auditoria Legal

- **Respeito aos Termos e robots.txt:** Coleta realizada exclusivamente em endpoints e caminhos autorizados.
- **LGPD:** Nao foram coletados dados pessoais de usuários.
- **Exclusão da Epic Games Store:** Substituída pelo Itch.io após identificação de proibições formais de scraping em seu ToS e proteções por Cloudflare.

---

## 4. Pré-processamento e Taxonomia (Pipeline ETL)

O tratamento unificou os esquemas heterogêneos no arquivo `data/processed/games_unificado.csv`:
- **Limpeza:** Tratamento de nulos, desduplicação por plataforma e ID, e remoção de pacotes (*packs*) da GOG.
- **Taxonomia Unificada (`genre_mapping.json`):** Mapeamento de centenas de tags originais em 13 Macro-Gêneros comparáveis (ex: *Simulação*, *Sobrevivência*, *Tiro*, *Ação*, *RPG*).

---

## 5. Resultados e Análise Exploratória

A análise sobre o dataset unificado final com **11.096 registros** revelou:
1. **Concentração de Consumo:** *Simulação* lidera o volume de audiência ativa (~4,4 milhões de jogadores), seguido por *Sobrevivência* (~2,5M) e *Tiro* (~2,4M).
2. **Distribuição da Oferta:** A GOG concentra a maior oferta de títulos em *Ação* e *Aventura*, enquanto o Itch.io destaca-se em *Puzzle* e *Estratégia*.
3. **Gêneros em Ascensão:** *Simulação*, *Sobrevivência* e *Tiro* concentram o maior número de títulos em tendência (*Em Alta*).

---

## 6. Conclusões

O projeto comprovou a eficácia da engenharia de dados e da raspagem ética para superar a fragmentação do mercado de jogos. O pipeline desenvolvido é modular, reprodutível e resiliente.