def test_create_user(client):
    response = client.post("/users", json={
        "name": "Andreza",
        "email": "andreza@test.com"
    })
    assert response.status_code == 201
    data = response.get_json()
    assert data["name"] == "Andreza"

def test_get_users(client):
    client.post("/users", json={
        "name": "Teste",
        "email": "teste@test.com"
    })

    response = client.get("/users")
    assert response.status_code == 200
    data = response.get_json()
    assert len(data) >= 1

def test_duplicate_email(client):
    client.post("/users", json={
        "name": "Andreza",
        "email": "andreza@test.com"
    })

    response = client.post("/users", json={
        "name": "Outra",
        "email": "andreza@test.com"
    })
    assert response.status_code == 400

def test_create_user_invalid_data(client):
    """Verifica se a validação de segurança do Service bloqueia e-mails falsos."""
    response = client.post("/users", json={
        "name": "Andreza",
        "email": "email-sem-arroba"
    })
    assert response.status_code == 400
    assert "error" in response.get_json()

def test_sql_injection_attempt(client):
    """
    Verifica se o sistema trata comandos SQL como texto simples.
    Isso prova que o SQLAlchemy está parametrizando as entradas corretamente.
    """
    malicious_name = "'; DROP TABLE users; --"
    response = client.post("/users", json={
        "name": malicious_name,
        "email": "security@test.com"
    })
    # O esperado é 201 (sucesso), pois o nome é apenas uma string comum para o ORM
    assert response.status_code == 201
    data = response.get_json()
    # O banco NÃO deve ter sido dropado e o nome deve estar íntegro
    assert data["name"] == malicious_name