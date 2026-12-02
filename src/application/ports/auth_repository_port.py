from abc import ABC, abstractmethod
from src.application.domain.usuario import Usuario

class IAuthRepository(ABC):
    @abstractmethod
    async def save(self, usuario: Usuario): ...

    @abstractmethod
    async def find_by_email(self, email: str) -> Usuario | None: ...
