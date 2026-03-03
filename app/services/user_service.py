import logging
from app.repositories.user_repository import UserRepository
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from app import db

# Configuração básica de logging (Em prod, usaríamos JSON formatter)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class UserService:

    @staticmethod
    def validate_user_data(data):
        """Validação simples de sanidade de dados (Data Quality)."""
        if not data or 'name' not in data or 'email' not in data:
            return False, "Dados incompletos: 'name' e 'email' são obrigatórios."
        if "@" not in data['email']:
            return False, "Formato de e-mail inválido."
        return True, None

    @staticmethod
    def create_user(data):
        # 1. Validação de Entrada (Segurança contra payloads inválidos)
        is_valid, error_msg = UserService.validate_user_data(data)
        if not is_valid:
            logger.warning(f"Tentativa de criação com dados inválidos: {data}")
            return {"error": error_msg}

        try:
            user = UserRepository.create(data["name"], data["email"])
            logger.info(f"Usuário criado com sucesso: ID {user.id} | Email: {user.email}")
            return user
        except IntegrityError:
            db.session.rollback()
            logger.error(f"Conflito de unicidade: Email {data['email']} já existe.")
            return {"error": "Usuário com este email já existe."}
        except SQLAlchemyError as e:
            db.session.rollback()
            logger.critical(f"Erro de banco de dados ao criar usuário: {str(e)}")
            return {"error": "Erro interno de persistência."}

    @staticmethod
    def update_user(user_id, data):
        user = UserRepository.get_by_id(user_id)
        if not user:
            logger.warning(f"Tentativa de atualização de usuário inexistente: ID {user_id}")
            return None
        
        # Validação antes de atualizar
        is_valid, error_msg = UserService.validate_user_data(data)
        if not is_valid:
            return {"error": error_msg}

        try:
            updated_user = UserRepository.update(user, data["name"], data["email"])
            logger.info(f"Usuário ID {user_id} atualizado com sucesso.")
            return updated_user
        except Exception as e:
            logger.error(f"Erro ao atualizar usuário ID {user_id}: {str(e)}")
            return None

    @staticmethod
    def delete_user(user_id):
        user = UserRepository.get_by_id(user_id)
        if not user:
            logger.warning(f"Tentativa de exclusão de ID inexistente: {user_id}")
            return False
            
        try:
            UserRepository.delete(user)
            logger.info(f"AUDIT: Usuário ID {user_id} removido do sistema.")
            return True
        except Exception as e:
            logger.error(f"Erro crítico ao deletar ID {user_id}: {str(e)}")
            return False

    @staticmethod
    def list_users():
        return UserRepository.get_all()

    @staticmethod
    def get_user(user_id):
        return UserRepository.get_by_id(user_id)