from src.application.ports.auth_repository_port import IAuthRepository
from src.application.domain.usuario import Usuario
from src.infrastructure.config.security import get_password_hash, verificar_senha, criar_token_acesso

class AuthService:
    def __init__(self, auth_repository: IAuthRepository):
        self.auth_repository = auth_repository

    async def criar_conta(self, usuario: Usuario):
        usuario_existente = await self.auth_repository.find_by_email(usuario.email)
        if usuario_existente:
            raise ValueError("Usuário já existe")
        
        usuario.senha = get_password_hash(usuario.senha)
        return await self.auth_repository.save(usuario)

    async def login(self, email, senha):
        usuario = await self.auth_repository.find_by_email(email)
        if not usuario or not verificar_senha(senha, usuario.senha):
            return None
        
        # Gera o token com a expiração correta
        token = criar_token_acesso({"sub": str(usuario.email)}) # Usando email ou ID como subject
        return token