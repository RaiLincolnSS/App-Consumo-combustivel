# MotoFuel 🏍️⛽ — Controle de Consumo de Combustível

Aplicação web para registrar, medir e visualizar o consumo de combustível semanal da sua motocicleta.

## Stack

- **Backend:** Python 3.11 + Flask
- **Banco de Dados:** SQLite (com persistência via Docker Volume)
- **Frontend:** Jinja2 + Bootstrap 5 + Chart.js
- **Infraestrutura:** Docker + Docker Compose

## Como Executar

```bash
# Construir e iniciar o container
docker compose up -d --build

# Acessar no navegador
http://localhost:5000
```

## Funcionalidades

- 📊 **Dashboard** — Indicadores de consumo médio, gasto total, km rodados
- 📝 **Cadastro** — Formulário com cálculo automático de Km/L
- 📋 **Histórico** — Listagem completa com opção de exclusão
- 📈 **Gráfico** — Evolução do consumo ao longo do tempo

## Estrutura do Projeto

```
├── app/
│   ├── __init__.py
│   ├── database.py      # Conexão e schema SQLite
│   └── routes.py         # Rotas Flask
├── templates/
│   ├── base.html         # Template base (layout + CSS)
│   ├── dashboard.html    # Dashboard com KPIs e gráfico
│   ├── cadastro.html     # Formulário de cadastro
│   └── historico.html    # Listagem do histórico
├── data/                  # Volume: banco SQLite (criado automaticamente)
├── run.py                 # Ponto de entrada
├── requirements.txt
├── Dockerfile
└── docker-compose.yml
```

## Parar o Container

```bash
docker compose down
```
