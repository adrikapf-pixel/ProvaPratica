# Controller da API - as rotas daqui respondem DADOS em JSON.
#
#   Metodo   Endereco                 O que faz       Sucesso   Recusas
#   GET      /api/palestrantes            lista todos     200       401
#   GET      /api/palestrantes/<id>       devolve um      200       401 404   <- ITEM 7
#   DELETE   /api/palestrantes/<id>       remove          204       401 404   <- ITEM 9
#
# Toda recusa tem o mesmo formato: {"erro": "mensagem"}.

from flask import Blueprint, request, session, jsonify
from models.palestrante import Palestrante
from dao.palestrante_dao import PalestranteDAO

api_bp = Blueprint("api", __name__, url_prefix="/api")


@api_bp.before_request
def exigir_login():
    if not session.get("usuario_id"):
        return jsonify({"erro": "Autenticacao necessaria."}), 401




# ===== ITEM 7 ========================================================
# Escreva aqui a rota GET /api/palestrantes/<id>, que devolve UM registro.
# Se o id nao existir, a resposta e 404 com {"erro": "Palestrante nao encontrado."}.
# =====================================================================
@api_bp.route("/palestrantes/<int:id>", methods=["GET"])
def buscar_palestrante(id):
    palestrante = PalestranteDAO.buscar_por_id(id)
    if palestrante:
        return jsonify(palestrante.para_dicionario())
    else:
        return jsonify({"erro": "Palestrante nao encontrado."}), 404


# ===== ITEM 9 ========================================================
# Escreva aqui a rota DELETE /api/palestrantes/<id>, que remove UM registro.
# Sucesso: 204, sem corpo. Se o id nao existir: 404 com
# {"erro": "Palestrante nao encontrado."}.
# =====================================================================
@api_bp.route("/palestrantes/<int:id>", methods=["DELETE"])
def deletar_palestrante(id):
    palestrante = PalestranteDAO.buscar_por_id(id)
    if palestrante:
        PalestranteDAO.excluir(palestrante)
        return '', 204  # sucesso, sem conteúdo no corpo
    else:
        return jsonify({"erro": "Palestrante nao encontrado."}), 404


