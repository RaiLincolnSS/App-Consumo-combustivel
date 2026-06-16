# ─── Dockerfile para MotoFuel (Flask + Gunicorn) ───
# Imagem base leve com Python 3.11 sobre Alpine
FROM python:3.11-slim

# Metadados
LABEL maintainer="MotoFuel App"
LABEL description="Aplicação de controle de consumo de combustível"

# Variáveis de ambiente para Python
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DATABASE_PATH=/data/combustivel.db

# Diretório de trabalho dentro do container
WORKDIR /app

# Copia e instala dependências primeiro (cache de build otimizado)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia o restante do código da aplicação
COPY . .

# Cria o diretório de dados (será sobrescrito pelo volume)
RUN mkdir -p /data

# Expõe a porta 5000
EXPOSE 5000

# Usa Gunicorn em produção (2 workers para app leve)
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "--access-logfile", "-", "run:app"]
