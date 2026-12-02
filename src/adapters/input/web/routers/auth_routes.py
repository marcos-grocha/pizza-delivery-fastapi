from fastapi import APIRouter, Depends
from src.adapters.input.web.controllers.auth_controller import AuthController
from src.adapters.input.web.views.usuario_form import UsuarioForm
from src.adapters.input.web.views.login_form import LoginForm
from src.dependencies import get_auth_controller

auth_router = APIRouter(prefix="/auth", tags=["auth"])

@auth_router.post("/criar_conta")
async def criar_conta(usuario: UsuarioForm, controller: AuthController = Depends(get_auth_controller)):
    return await controller.criar_conta(usuario)

@auth_router.post("/login")
async def login(login_form: LoginForm, controller: AuthController = Depends(get_auth_controller)):
    return await controller.login(login_form)
