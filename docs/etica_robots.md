# Auditoria Ética, `robots.txt` e Termos de Serviço (ToS)

> **Responsável:** Victor Emanuel Oliveira Silva  
> **Status:** Quase Concluído (Faltando Organização)

---

## 1. Visão Geral Ética e LGPD

- Este projeto adota princípios de coleta ética e responsável, alinhados à LGPD (Lei nº 13.709/2018). A coleta é realizada exclusivamente para fins acadêmicos relacionados à disciplina IMD1152 (Coleta e Raspagem de Dados) (UFRN), sem qualquer objetivo comercial. Não são coletados dados pessoais de usuários (nomes, e-mails, identificadores) (conforme a LGPD), apenas metadados públicos dos jogos (título, gênero, preço, tags). Todas as requisições utilizam um `User-Agent` acadêmico identificável e respeitam intervalos de taxa (`rate limiting`) para evitar sobrecarga nos servidores, garantindo uma relação colaborativa e transparente com as plataformas.

TODO: Descrever princípios éticos adotados (coleta exclusivamente acadêmica, ausência de dados pessoais conforme LGPD, identificação via `User-Agent` da UFRN, controle de taxa de requisições).

---

## 2. Auditoria de `robots.txt` e ToS por Plataforma

### 2.1. Steam / SteamSpy
- **URL verificada:** 'https://store.steampowered.com/robots.txt'
(robots.txt do SteamSpy indisponível)
- **Diretivas `robots.txt` relevantes:**
User-Agent: *
Disallow: /share/
Disallow: /news/externalpost/
Disallow: /account/emailoptout/?*token=
Disallow: /account/notificationsettings/?*token=
Disallow: /login/?*guestpasskey=
Disallow: /join/?*redir=
Disallow: /account/ackgift/
Disallow: /email/
Disallow: /widget/

- **Método adotado (API / Endpoints permitidos):** A coleta é realizada exclusivamente por meio de APIs públicas, sem qualquer Web Scraping HTML na loja. O código (`collectors/steam_collector.py`) consome a SteamSpy API (`steamspy.com/api.php`) para rankings e metadados de gênero/tags, e a Steam Web API (`api.steampowered.com/ISteamUserStats/GetNumberOfCurrentPlayers/v1/`) para obter jogadores online em tempo real. As rotas bloqueadas pelo `robots.txt` (como `/login`, `/account/`, `/widget/`) foram integralmente ignoradas. O acesso é feito via `EthicalHTTPClient`, que injeta o `User-Agent` acadêmico e o intervalo de 1,5s entre as chamadas, evitando sobrecarga.

### 2.2. Roblox
- **URL verificada:** 'https://www.roblox.com/robots.txt'
- **Diretivas `robots.txt` relevantes:** 
User-agent: *
Disallow: /catalog/contents
Disallow: /catalog/html
Disallow: /client-status
Disallow: /data/
Disallow: /game/report-event
Disallow: /game/report-stats
Disallow: /reports/
Disallow: /badges/
Sitemap: https://www.roblox.com/sitemap-games.xml

- **Método adotado (APIs públicas):** A coleta utiliza os endpoints públicos da Roblox, sem interação com a interface do site. O código (`collectors/roblox_gog_collector.py`) consome a Explore API (`apis.roblox.com/explore-api/v1/get-sorts` e `/get-sort-content`) para descobrir tendências e a Games API (`games.roblox.com/v1/games`) para detalhes em lote. As rotas bloqueadas pelo `robots.txt` (como `/catalog/html`, `/data/`, `/reports/`, `/badges/`) foram respeitadas e não são acessadas. Todas as requisições passam pelo `EthicalHTTPClient`, controlando a taxa de acesso e identificando a origem acadêmica.

### 2.3. GOG
- **URL verificada:** 'https://www.gog.com/robots.txt'
- **Diretivas `robots.txt` relevantes:**
User-agent: * 
Disallow: /upload/
Disallow: /www/
Disallow: /downloader2/
Disallow: /galaxy_notifications/
Disallow: /unsubscribe/
Disallow: /profile

- **Método adotado (Catálogo JSON público):** Devido às restrições do ToS da GOG quanto ao uso de ferramentas de extração em sua interface, não realizamos Web Scraping HTML. O código (`collectors/roblox_gog_collector.py`) consome o endpoint JSON público e paginado da GOG (`catalog.gog.com/v1/catalog`), respeitando o limite de 48 produtos por página. As rotas proibidas pelo `robots.txt` (como `/profile` e `/upload/`) foram ignoradas. A coleta utiliza o `EthicalHTTPClient` para garantir o respeito ao limite de requisições.

### 2.4. Itch.io
- **URL verificada:** 'https://itch.io/robots.txt'
- **Diretivas `robots.txt` relevantes:**
User-agent: *
Disallow: /embed/
Disallow: /embed-upload/
Disallow: /search
Disallow: /checkout/
Disallow: /game/download/
Disallow: /bundle/download/
Disallow: /register-for-purchase/
Disallow: /email-feedback/
Sitemap: 'https://itch.io/sitemap.xml'

- **Método adotado (Web Scraping HTML em rotas permitidas):** O código (`collectors/itchio_collector.py`) realiza a extração de dados (via BeautifulSoup) restrita exclusivamente às rotas de listagem pública (`/games/genre-*` e `/games/tag-*`). As rotas sensíveis bloqueadas pelo robots.txt (`/search`, `/checkout/`, `/game/download/`) nunca são acessadas. Para mitigar qualquer impacto nos servidores, o scraper impõe um limite máximo de 5 páginas por caminho (`MAX_PAGES_PER_PATH`) e utiliza o `EthicalHTTPClient`, garantindo o atraso de 1,5s entre requisições e a identificação via `User-Agent`.

---

## 3. Justificativa Ética de Exclusão da Epic Games Store

- A **Epic Games Store** foi propositalmente descartada do escopo deste projeto devido a restrições severas em seus Termos de Serviço e à presença de mecanismos anti-bot. O ToS da Epic proíbe expressamente o uso de "bot software or services to automate your use of Licensed Products" e "automated scripts to collect information from or otherwise interact with the Services". Além da proibição contratual, a plataforma implementa desafios técnicos (como CAPTCHAs e renderização via JavaScript) que inviabilizam a coleta automatizada sem contornar as proteções, mas isso violaria os princípios éticos e legais do projeto. Portanto, a exclusão da Epic é uma decisão de conformidade ética, priorizando o respeito aos termos de uso e a integridade técnica do ecossistema.

TODO: Documentar as restrições encontradas nos Termos de Serviço da Epic Games e as proteções anti-bot identificadas, justificando o descarte proposital da plataforma como decisão ética de conformidade.

---

## 4. Política de Rate Limiting e `User-Agent`

- A política de Rate Limiting e identificação é implementada pela classe `EthicalHTTPClient` (`collectors/utils.py`) e parametrizada em `config/settings.py`:

    - **`User-Agent` Acadêmico:** Configurado como `IMD1152-GameGenres-UFRN/1.0 (Academic Research IMD/UFRN; https://github.com/SEU-USUARIO/projeto-coleta-e-raspagem-de-dados; contato-equipe@ufrn.edu.br)`. Isso permite que os administradores dos sites identifiquem a origem acadêmica do tráfego;

    - **`RATE_LIMIT_SECONDS`:** Definido como 1.5. O cliente aplica um atraso (`sleep`) para garantir um intervalo mínimo de 1,5 segundos entre requisições consecutivas, evitando sobrecarga.

    - **Timeout e Retentativas:** O `REQUEST_TIMEOUT` é de 15 segundos. Em caso de falhas de rede ou bloqueios temporários, o cliente tenta até `MAX_RETRIES = 3` vezes com um `BACKOFF_FACTOR = 1.0` (espera exponencial entre as tentativas).

    - **Tratamento de HTTP 429 (Too Many Requests):** O `EthicalHTTPClient` utiliza a estratégia `Retry` da biblioteca `urllib3` com a flag `respect_retry_after_header=True`. Se um servidor retornar HTTP 429 (ou 500, 502, 503, 504), o cliente aguardará o tempo exato solicitado pelo servidor no cabeçalho Retry-After antes de tentar novamente, garantindo total respeito aos limites impostos.

TODO: Registrar os valores definidos em `config/settings.py` e `collectors/utils.py` (atraso entre requisições, tratamento de HTTP 429 e `User-Agent` identificável).
