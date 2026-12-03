# Controller de PAGINAS - todas as rotas daqui respondem HTML ou
# redirecionamento.

from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask import session
from models.palestrante import Palestrante
from dao.palestrante_dao import PalestranteDAO

palestrante_bp = Blueprint("palestrante", __name__)
from flask import session, redirect, url_for, flash

@palestrante_bp.before_request
def proteger_rotas():
    if "usuario_logado" not in session:
        flash("Você precisa estar logado para acessar esta página.")
        return redirect(url_for("auth.login"))  # Ajuste aqui para o nome da sua rota de login



# ===== ITEM 5 ========================================================
# Hoje qualquer pessoa abre as paginas deste Blueprint sem entrar no
# sistema. Escreva aqui a protecao, em um ponto so.
# =====================================================================



# Listagem (GET) e cadastro (POST) na mesma rota
@palestrante_bp.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        palestrante = Palestrante(
            nome=request.form["nome"],
            tema=request.form["tema"],
            minutos=request.form["minutos"]
        )
        PalestranteDAO.salvar(palestrante)
        flash("Palestrante cadastrado.")
        return redirect(url_for("palestrante.index"))

    # ===== ITEM 3 ====================================================
    # Conte aqui, na SESSAO, quantas vezes esta pessoa abriu a listagem.
    # A chave deve se chamar "visitas". O template ja exibe o valor.
    # =================================================================

    visitas = session.get("visitas", 0)  # Pega atual ou inicia em 0
    visitas += 1                         # Soma 1
    session["visitas"] = visitas         # Atualiza a sessão
    return render_template("index.html", palestrantes=PalestranteDAO.listar())
    


# Edicao - GET mostra o formulario preenchido
#@palestrante_bp.route("/editar/<int:id>", methods=["GET", "POST"])
#def editar(id):
 #   palestrante = PalestranteDAO.buscar_por_id(id)

    # ===== ITEM 4 ====================================================
    # O formulario de edicao e enviado para esta rota por POST, mas nada
    # e gravado. Trate aqui o envio: grave a alteracao e volte a listagem.
    # =================================================================
@palestrante_bp.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    palestrante = PalestranteDAO.buscar_por_id(id)

    if request.method == "POST":
        palestrante.nome = request.form["nome"]
        palestrante.tema = request.form["tema"]
        palestrante.minutos = request.form["minutos"]

        PalestranteDAO.salvar(palestrante)

        flash("Palestrante atualizado.")
        return redirect(url_for("palestrante.index"))

    return render_template("editar.html", palestrante=palestrante)

    
# Exclusao
@palestrante_bp.route("/excluir/<int:id>", methods=["POST"])
def excluir(id):
    palestrante = PalestranteDAO.buscar_por_id(id)
    PalestranteDAO.excluir(palestrante)
    flash("Palestrante excluido.")
    return redirect(url_for("palestrante.index"))
