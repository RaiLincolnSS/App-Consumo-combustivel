"""
Rotas da Aplicação Flask — Consumo de Combustível
Contém as rotas para cadastro, listagem e dashboard de abastecimentos.
"""

from flask import Flask, render_template, request, redirect, url_for, flash
from app.database import get_db, init_db

# Inicialização do Flask
app = Flask(__name__, template_folder="../templates", static_folder="../static")
app.secret_key = "moto-consumo-2024-secret-key"


@app.before_request
def before_first_request():
    """Garante que o banco de dados está inicializado antes de qualquer requisição."""
    init_db()


# ──────────────────────────────────────────────
# ROTA: Página Inicial — Dashboard / Resumo
# ──────────────────────────────────────────────
@app.route("/")
def dashboard():
    """
    Exibe o dashboard com os indicadores:
    - Média geral de consumo (Km/L)
    - Gasto total acumulado (R$)
    - Total de abastecimentos
    - Últimos 5 abastecimentos
    """
    conn = get_db()
    cursor = conn.cursor()

    # Indicadores gerais
    cursor.execute("""
        SELECT
            COUNT(*) as total_abastecimentos,
            COALESCE(SUM(valor_total), 0) as gasto_total,
            COALESCE(AVG(media_kml), 0) as media_geral_kml,
            COALESCE(SUM(km_rodados), 0) as km_total,
            COALESCE(SUM(litros), 0) as litros_total
        FROM abastecimentos
    """)
    resumo = cursor.fetchone()

    # Últimos 5 abastecimentos para o mini-histórico do dashboard
    cursor.execute("""
        SELECT * FROM abastecimentos
        ORDER BY data DESC, id DESC
        LIMIT 5
    """)
    ultimos = cursor.fetchall()

    # Dados para o gráfico de evolução de consumo (Km/L ao longo do tempo)
    cursor.execute("""
        SELECT data, media_kml FROM abastecimentos
        ORDER BY data ASC, id ASC
    """)
    grafico_dados = cursor.fetchall()

    conn.close()

    return render_template(
        "dashboard.html",
        resumo=resumo,
        ultimos=ultimos,
        grafico_dados=grafico_dados,
    )


# ──────────────────────────────────────────────
# ROTA: Cadastro de Abastecimento
# ──────────────────────────────────────────────
@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    """
    GET: Exibe o formulário de cadastro.
    POST: Processa e salva o novo abastecimento.
    Calcula automaticamente a média Km/L antes de salvar.
    """
    if request.method == "POST":
        try:
            data = request.form["data"]
            km_rodados = float(request.form["km_rodados"])
            litros = float(request.form["litros"])
            valor_total = float(request.form["valor_total"])

            # Validação básica
            if km_rodados <= 0 or litros <= 0 or valor_total <= 0:
                flash("Todos os valores devem ser maiores que zero.", "danger")
                return redirect(url_for("cadastro"))

            # Cálculo automático da média Km/L
            media_kml = round(km_rodados / litros, 2)

            # Inserção no banco de dados
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO abastecimentos (data, km_rodados, litros, valor_total, media_kml)
                VALUES (?, ?, ?, ?, ?)
            """,
                (data, km_rodados, litros, valor_total, media_kml),
            )
            conn.commit()
            conn.close()

            flash(
                f"Abastecimento registrado com sucesso! Média: {media_kml} Km/L",
                "success",
            )
            return redirect(url_for("dashboard"))

        except (ValueError, KeyError) as e:
            flash(f"Erro ao processar os dados: {str(e)}", "danger")
            return redirect(url_for("cadastro"))

    return render_template("cadastro.html")


# ──────────────────────────────────────────────
# ROTA: Histórico de Abastecimentos
# ──────────────────────────────────────────────
@app.route("/historico")
def historico():
    """
    Lista todos os abastecimentos ordenados do mais recente
    para o mais antigo.
    """
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM abastecimentos
        ORDER BY data DESC, id DESC
    """)
    abastecimentos = cursor.fetchall()
    conn.close()

    return render_template("historico.html", abastecimentos=abastecimentos)


# ──────────────────────────────────────────────
# ROTA: Excluir Abastecimento
# ──────────────────────────────────────────────
@app.route("/excluir/<int:id>", methods=["POST"])
def excluir(id):
    """Remove um registro de abastecimento pelo ID."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM abastecimentos WHERE id = ?", (id,))
    conn.commit()
    conn.close()

    flash("Registro excluído com sucesso.", "warning")
    return redirect(url_for("historico"))
