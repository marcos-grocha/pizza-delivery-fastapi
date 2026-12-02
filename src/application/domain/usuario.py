class Usuario():
    def __init__(self, nome: str, email: str, senha: str, ativo: bool, admin: bool):
        self.nome = nome
        self.email = email
        self.senha = senha
        self.ativo = ativo
        self.admin = admin
