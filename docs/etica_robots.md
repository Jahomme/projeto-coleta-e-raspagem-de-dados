# Auditoria Ética, `robots.txt` e Termos de Serviço (ToS)

> **Responsável:** Victor Emanuel Oliveira Silva  
> **Status:** Quase Concluído (Faltando organização e Plataformas)

---

## 1. Visão Geral Ética e LGPD

- Este projeto adota princípios de coleta ética e responsável, alinhados à LGPD (Lei nº 13.709/2018). A coleta é realizada exclusivamente para fins acadêmicos relacionados à disciplina IMD1152 (Coleta e Raspagem de Dados) (UFRN), sem qualquer objetivo comercial. Não são coletados dados pessoais de usuários (nomes, e-mails, identificadores) (conforme a LGPD), apenas metadados públicos dos jogos (título, gênero, preço, tags). Todas as requisições utilizam um User-Agent acadêmico identificável e respeitam intervalos de taxa (rate limiting) para evitar sobrecarga nos servidores, garantindo uma relação colaborativa e transparente com as plataformas.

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

- **Método adotado (API / Endpoints permitidos):** TODO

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

- **Método adotado (APIs públicas):** Consumo dos Endpoints JSON públicos da API oficial de jogos, capturar experiências populares, jogadores ativos no momento, a contagem de visitas e categorias, respeintando os acessos não permitidos (Disallow).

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

- **Método adotado (Catálogo JSON público):** TODO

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

- **Método adotado (Web Scraping HTML em rotas permitidas):** O robots.txt do Itch.io bloqueia rotas sensíveis como /search, /checkout/ e /game/download/. A coleta restringe-se às rotas públicas de listagem (como /games/genre-* e /games/tag-*), que são permitidas. O scraping é feito com BeautifulSoup em no máximo 5 páginas por caminho para evitar sobrecarga. O scraper utiliza a classe EthicalHTTPClient, garantindo que o tráfego seja identificável e espaçado, respeitando o uso aceitável do serviço.

---

## 3. Justificativa Ética de Exclusão da Epic Games Store

- A Epic Games Store foi propositalmente descartada do escopo deste projeto devido a restrições severas em seus Termos de Serviço e à presença de mecanismos anti-bot. O ToS da Epic proíbe expressamente o uso de "bot software or services to automate your use of Licensed Products" e "automated scripts to collect information from or otherwise interact with the Services". Além da proibição contratual, a plataforma implementa desafios técnicos (como CAPTCHAs e renderização via JavaScript) que inviabilizam a coleta automatizada sem contornar as proteções, mas isso violaria os princípios éticos e legais do projeto. Portanto, a exclusão da Epic é uma decisão de conformidade ética, priorizando o respeito aos termos de uso e a integridade técnica do ecossistema.

TODO: Documentar as restrições encontradas nos Termos de Serviço da Epic Games e as proteções anti-bot identificadas, justificando o descarte proposital da plataforma como decisão ética de conformidade.

---

## 4. Política de Rate Limiting e `User-Agent`

- A política de Rate Limiting e identificação é implementada pela classe EthicalHTTPClient (collectors/utils.py) e parametrizada em config/settings.py:

 - User-Agent Acadêmico: Configurado como IMD1152-GameGenres-UFRN/1.0 (Academic Research IMD/UFRN; https://github.com/SEU-USUARIO/projeto-coleta-e-raspagem-de-dados; contato-equipe@ufrn.edu.br). Isso permite que os administradores dos sites identifiquem a origem acadêmica do tráfego;

 - RATE_LIMIT_SECONDS: Definido como 1.5. O cliente aplica um atraso (sleep) para garantir um intervalo mínimo de 1,5 segundos entre requisições consecutivas, evitando sobrecarga.

 - Timeout e Retentativas: O REQUEST_TIMEOUT é de 15 segundos. Em caso de falhas de rede ou bloqueios temporários, o cliente tenta até MAX_RETRIES = 3 vezes com um BACKOFF_FACTOR = 1.0 (espera exponencial entre as tentativas).

 - Tratamento de HTTP 429 (Too Many Requests): O EthicalHTTPClient utiliza a estratégia Retry da biblioteca urllib3 com a flag respect_retry_after_header=True. Se um servidor retornar HTTP 429 (ou 500, 502, 503, 504), o cliente aguardará o tempo exato solicitado pelo servidor no cabeçalho Retry-After antes de tentar novamente, garantindo total respeito aos limites impostos.

TODO: Registrar os valores definidos em `config/settings.py` e `collectors/utils.py` (atraso entre requisições, tratamento de HTTP 429 e `User-Agent` identificável).
