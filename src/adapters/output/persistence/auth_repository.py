from sqlalchemy.orm import Session
from src.application.ports.auth_repository_port import IAuthRepository
from src.application.domain.usuario import Usuario
from src.adapters.output.persistence.models import UsuarioModel

class AuthRepository(IAuthRepository):
    def __init__(self, session: Session):
        self.session = session

    async def save(self, usuario: Usuario):
        usuario_model = UsuarioModel(
            nome=usuario.nome,
            email=usuario.email,
            senha=usuario.senha,
            ativo=usuario.ativo,
            admin=usuario.admin
        )
        self.session.add(usuario_model)
        self.session.commit()
        self.session.refresh(usuario_model)
        return usuario

    async def find_by_email(self, email: str) -> Usuario | None:
        usuario_model = self.session.query(UsuarioModel).filter(UsuarioModel.email == email).first()
        if usuario_model:
            return Usuario(
                nome=usuario_model.nome,
                email=usuario_model.email,
                senha=usuario_model.senha,
                ativo=usuario_model.ativo,
                admin=usuario_model.admin
            )
        return None
