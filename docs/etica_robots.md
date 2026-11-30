# Auditoria Ética, `robots.txt` e Termos de Serviço (ToS)

**Projeto:** Mapeamento Multiplataforma de Gêneros e Subgêneros de Jogos Digitais (IMD1152)
**Documentos:** https://drive.google.com/drive/folders/1frHKnbDw6wpGj_3xM11QMm7Ndlvlj8-u?usp=sharing 

---

## 1. Visão Geral Ética e LGPD

O projeto adota princípios estritos de raspagem ética:
- **Finalidade Acadêmica:** Coleta exclusivamente destinada à pesquisa acadêmica no âmbito da UFRN.
- **Conformidade com a LGPD (Lei nº 13.709/2018):** NENHUM dado pessoal identificável (PII) é coletado, processado ou armazenado. Apenas metadados públicos sobre produtos (preço, gênero, contadores de jogadores ativos, avaliações) foram extraídos.
- **Transparência HTTP:** Todas as requisições identificam explicitamente a origem acadêmica através do cabeçalho `User-Agent`.
- **Proteção aos Servidores:** Aplicação de *rate limiting* de 1,5s por requisição e gerenciamento de retentativas com *backoff* exponencial para evitar sobrecarga.

---

## 2. Auditoria por Plataforma

### 2.1. Steam / SteamSpy
- **Método:** APIs REST públicas (`steamspy.com/api.php` e `api.steampowered.com`).
- **robots.txt / ToS:** Acesso realizado estritamente por endpoints públicos de integração de dados, respeitando limites de requisições.

### 2.2. Roblox
- **Método:** Explore API e Games API v1 (`apis.roblox.com` e `games.roblox.com`).
- **robots.txt / ToS:** Respeito integral às rotas `/catalog/contents`, `/data/` e `/reports/` (Disallow). Apenas endpoints de consulta de universos públicos foram utilizados.

### 2.3. GOG
- **Método:** Catálogo JSON público (`catalog.gog.com/v1/catalog`).
- **robots.txt / ToS:** Consulta paginada aos dados abertos da loja pública, sem requisição a diretórios restritos (`/profile`, `/downloader2/`).

### 2.4. Itch.io
- **Método:** Web Scraping HTML via BeautifulSoup.
- **robots.txt / ToS:** As requisições limitam-se às rotas públicas de listagem por gênero e tag (ex: `/games/genre-action`). Foram explicitamente ignoradas as rotas proibidas pelo `robots.txt` (`/search`, `/checkout/`, `/game/download/`).

---

## 3. Justificativa Ética de Exclusão da Epic Games Store

Durante o estudo de viabilidade técnica, identificou-se que a Epic Games Store:
1. Proíbe expressamente em seus Termos de Serviço (ToS) o uso de mecanismos automatizados, *spiders* ou *scrapers* em suas páginas.
2. Emprega proteção anti-bot agressiva (Cloudflare Bot Management / CAPTCHA).

Em respeito às boas práticas de ética na web ensinadas na disciplina, a plataforma foi **descartada voluntariamente**, sendo substituída pelo **Itch.io**.