from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from datetime import datetime, timedelta, timezone
from dependencies import pegar_sessao, verificar_token
from jose import jwt
from main import ALGORITHM, SECRET_KEY, ACCESS_TOKEN_EXPIRE_MINUTES
from models import Usuario
from schemas import UsuarioSchema, LoginSchema
from sqlalchemy.orm import Session

# Determina a rota
auth_router = APIRouter(prefix="/auth", tags=["auth"])

def criar_token(id_usuario):
    data_expiracao = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    dic_info = { "sub": str(id_usuario), "exp": data_expiracao }
    jwt_codificado = jwt.encode(dic_info, SECRET_KEY, ALGORITHM)
    return jwt_codificado

def autenticar_usuario(email, senha, session):
    usuario = session.query(Usuario).filter(Usuario.email==email).first()
    if not usuario:
        return False
    elif usuario.senha != senha:
        return False
    else:
        return usuario

@auth_router.get("/")
async def autenticar():
    return {"mensagem": "Você acessou a rota de autenticação", "autenticação": False}

# Rota "/criar_conta" está em migração para arquitetura hexagonal, servindo apenas como consulta agora
# @auth_router.post("/criar_conta")
# async def criar_conta(usuario_schema: UsuarioSchema, session: Session = Depends(pegar_sessao)):
#     usuario = session.query(Usuario).filter(Usuario.email==usuario_schema.email).first()

#     if usuario:
#         raise HTTPException(status_code=400, detail="Usuário já existe")
#     else:
#         novo_usuario = Usuario(
#             nome=usuario_schema.nome,
#             email=usuario_schema.email,
#             senha=usuario_schema.senha,
#             ativo=usuario_schema.ativo,
#             admin=usuario_schema.admin
#             )
#         session.add(novo_usuario)
#         session.commit()
#         return {"mensagem": f"Usuário criado com sucesso! {usuario_schema.email}"}
    
# Rota "/login" está em migração para arquitetura hexagonal, servindo apenas como consulta agora
# @auth_router.post("/login")
# async def login(login_schema: LoginSchema, session: Session = Depends(pegar_sessao)):
#     usuario = autenticar_usuario(login_schema.email, login_schema.senha, session)

#     if not usuario:
#         raise HTTPException(status_code=400, detail="Usuário não encontrado ou credenciais inválidas")
#     else:
#         access_token = criar_token(usuario.id)
#         refresh_token = criar_token(usuario.id)
#         return {
#             "access_token": access_token,
#             "refresh_token": refresh_token,
#             "token_type": "Bearer"
#         }
    
@auth_router.post("/login-oauth")
async def login(login_oauth: OAuth2PasswordRequestForm = Depends(), session: Session = Depends(pegar_sessao)):
    usuario = autenticar_usuario(login_oauth.username, login_oauth.password, session)

    if not usuario:
        raise HTTPException(status_code=400, detail="Usuário não encontrado ou credenciais inválidas")
    else:
        access_token = criar_token(usuario.id)
        return {
            "access_token": access_token,
            "token_type": "Bearer"
        }
    
@auth_router.get("/refresh")
async def use_refresh_token(usuario: Usuario = Depends(verificar_token)):
    access_token = criar_token(usuario.id)
    return {
        "access_token": access_token,
        "token_type": "Bearer"
    }
