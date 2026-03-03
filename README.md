# 🚀 CRUD de Usuários - Python + Flask

Esta aplicação é um CRUD (Create, Read, Update, Delete) de usuários desenvolvida em Python utilizando o framework Flask. O projeto segue o padrão de arquitetura em camadas (Models, Routes, Services, Repositories) para garantir escalabilidade e organização.

## 🛠️ Tecnologias e Bibliotecas

- Backend: Flask (Python)
- ORM/Banco de Dados: SQLAlchemy com SQLite
- Testes: Pytest

## 🛡️ Testes Unitários e Segurança

A suíte de testes (Pytest) não apenas valida as funcionalidades, mas atua como uma camada de segurança ativa:

- **Proteção contra SQL Injection:** Valida se o ORM está parametrizando as entradas corretamente, tratando caracteres especiais como texto comum e não como comandos.

- **Integridade de Dados:** Garante o bloqueio de e-mails duplicados e a consistência das transações no banco de dados.

## 🏗️ Estrutura do Projeto

A aplicação utiliza o padrão de camadas para separação de responsabilidades:
- `run.py:` Ponto de entrada que inicializa o contexto da aplicação e o banco de dados.
- `user.py:` Modelo de dados (Entity) definindo o schema do usuário.
- `user_repository.py:` Abstração da camada de dados (Pattern Repository) para isolar consultas SQL.
- `user_service.py:` Camada de lógica de negócio, onde residem as validações de dados e logs de auditoria.
- `user_routes.py:` Definição dos Blueprints com rotas HTML e endpoints da API REST.

## Como Executar

1. Configurar o Ambiente

Crie um ambiente virtual:
```
Bash

python -m venv venv
```

Ative o ambiente virtual e instale as dependências necessárias:

**No Windows:**

```
Bash

venv\Scripts\activate 
pip install -r requirements.txt
```

**No Linux:**

```
Bash

source venv/bin/activate
pip install -r requirements.txt
```

2. Rodar a Aplicação

```
Bash

python run.pys
```

Acesse em: http://127.0.0.1:5000

3. Executar Testes

```
Bash

pytest test_users.py
```

## 🔗 Endpoints da API 

| Método |Endpoint | Função |
|:---|:---:|---:|
| GET | /users | Retorna a lista de todos os usuários.|
| GET | /users/{id} | Retorna detalhes de um usuário específico.|
| POST | /users | Adiciona um novo usuário via JSON.|
| PUT | /users/{id} | Atualiza os dados de um usuário existente.|
| DELETE | /users/{id} | Remove um usuário do sistema.|
