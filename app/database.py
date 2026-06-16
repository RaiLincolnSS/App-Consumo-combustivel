"""
Módulo de Banco de Dados
Gerencia a conexão e inicialização do SQLite.
O banco é armazenado em /data/combustivel.db dentro do container,
mapeado para ./data no host via Docker volume para persistência.
"""

import sqlite3
import os

# Caminho do banco de dados — usa variável de ambiente ou fallback local
DATABASE_PATH = os.environ.get("DATABASE_PATH", "data/combustivel.db")


def get_db():
    """Cria e retorna uma conexão com o banco SQLite."""
    conn = sqlite3.connect(DATABASE_PATH)
    # Retorna linhas como dicionários (acesso por nome de coluna)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """
    Inicializa o banco de dados criando a tabela 'abastecimentos'
    caso ela ainda não exista.
    """
    # Garante que o diretório do banco existe
    os.makedirs(os.path.dirname(DATABASE_PATH), exist_ok=True)

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS abastecimentos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            data DATE NOT NULL,
            km_rodados REAL NOT NULL,
            litros REAL NOT NULL,
            valor_total REAL NOT NULL,
            media_kml REAL NOT NULL
        )
    """)
    conn.commit()
    conn.close()
