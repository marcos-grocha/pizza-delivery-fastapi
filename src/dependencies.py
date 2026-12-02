from fastapi import Depends
from sqlalchemy.orm import Session
from src.infrastructure.config.database import get_db_session
from src.adapters.output.persistence.auth_repository import AuthRepository
from src.application.services.auth_service import AuthService
from src.adapters.input.web.controllers.auth_controller import AuthController

# 1. Injeta a Sessão do Banco no Repositório
def get_auth_repository(session: Session = Depends(get_db_session)):
    return AuthRepository(session)

# 2. Injeta o Repositório no Serviço
def get_auth_service(repository: AuthRepository = Depends(get_auth_repository)):
    return AuthService(repository)

# 3. Injeta o Serviço no Controller
def get_auth_controller(service: AuthService = Depends(get_auth_service)):
    return AuthController(service)