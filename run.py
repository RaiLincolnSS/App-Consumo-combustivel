"""
Ponto de entrada da aplicação Flask.
Importa o app e inicia o servidor.
"""

from app.routes import app

if __name__ == "__main__":
    # Executa em modo debug apenas em desenvolvimento
    # Em produção, o Gunicorn é usado (ver Dockerfile)
    app.run(host="0.0.0.0", port=5000, debug=True)
