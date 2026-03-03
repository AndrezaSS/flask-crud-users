from flask import Blueprint, request, jsonify, render_template, redirect, url_for
from app.services.user_service import UserService

user_bp = Blueprint("users", __name__)

# =====================
# HTML ROUTES
# =====================

@user_bp.route("/")
def index():
    users = UserService.list_users()
    return render_template("index.html", users=users)

@user_bp.route("/create", methods=["POST"])
def create_html():
    name = request.form["name"]
    email = request.form["email"]
    UserService.create_user({"name": name, "email": email})
    return redirect(url_for("users.index"))

@user_bp.route("/edit/<int:user_id>")
def edit_page(user_id):
    user = UserService.get_user(user_id)
    return render_template("edit.html", user=user)

@user_bp.route("/update/<int:user_id>", methods=["POST"])
def update_html(user_id):
    name = request.form["name"]
    email = request.form["email"]
    UserService.update_user(user_id, {"name": name, "email": email})
    return redirect(url_for("users.index"))

@user_bp.route("/delete/<int:user_id>")
def delete_html(user_id):
    UserService.delete_user(user_id)
    return redirect(url_for("users.index"))

# =====================
# API ROUTES
# =====================

# 1. GET /users: Retorna a lista de todos os usuários.
@user_bp.route("/users", methods=["GET"])
def list_users_api():
    users = UserService.list_users()
    return jsonify([u.to_dict() for u in users]), 200

# 2. GET /users/{id}: Retorna os detalhes de um usuário específico.
@user_bp.route("/users/<int:user_id>", methods=["GET"])
def get_user_api(user_id):
    user = UserService.get_user(user_id)
    if not user:
        return jsonify({"error": "Usuário não encontrado"}), 404
    return jsonify(user.to_dict()), 200

# 3. POST /users: Adiciona um novo usuário.
@user_bp.route("/users", methods=["POST"])
def create_user_api():
    data = request.json
    result = UserService.create_user(data)
    
    if isinstance(result, dict) and "error" in result:
        return jsonify(result), 400
        
    return jsonify(result.to_dict()), 201

# 4. PUT /users/{id}: Atualiza os dados de um usuário existente.
@user_bp.route("/users/<int:user_id>", methods=["PUT"])
def update_user_api(user_id):
    data = request.json
    user = UserService.update_user(user_id, data)
    if not user:
        return jsonify({"error": "Usuário não encontrado"}), 404
    return jsonify(user.to_dict()), 200

# 5. DELETE /users/{id}: Remove um usuário.
@user_bp.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user_api(user_id):
    success = UserService.delete_user(user_id)
    if not success:
        return jsonify({"error": "Usuário não encontrado"}), 404
    return jsonify({"message": "Usuário removido com sucesso"}), 200