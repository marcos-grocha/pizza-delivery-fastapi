from pydantic import BaseModel
from typing import Optional

class UsuarioForm(BaseModel):
    nome: str
    email: str
    senha: str
    ativo: Optional[bool] = True
    admin: Optional[bool] = False