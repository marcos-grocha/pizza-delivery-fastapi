from pydantic import BaseModel

class LoginForm(BaseModel):
    email: str
    senha: str
