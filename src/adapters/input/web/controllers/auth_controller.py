from fastapi import HTTPException
from src.application.services.auth_service import AuthService
from src.application.domain.usuario import Usuario
from src.adapters.input.web.views.usuario_form import UsuarioForm
from src.adapters.input.web.views.login_form import LoginForm

class AuthController:
    def __init__(self, auth_service: AuthService):
        self.auth_service = auth_service

    async def criar_conta(self, usuario_form: UsuarioForm):
        usuario = Usuario(
            nome=usuario_form.nome,
            email=usuario_form.email,
            senha=usuario_form.senha,
            ativo=usuario_form.ativo,
            admin=usuario_form.admin
        )
        
        try:
            await self.auth_service.criar_conta(usuario)
            return {"mensagem": f"Usuário criado com sucesso! {usuario.email}"}
        except ValueError as e:
            raise HTTPException(status_code=400, detail=str(e))

    async def login(self, login_form: LoginForm):
        token = await self.auth_service.login(login_form.email, login_form.senha)
        
        if not token:
            raise HTTPException(status_code=400, detail="Usuário não encontrado ou credenciais inválidas")
        
        return {"access_token": token, "token_type": "bearer"}