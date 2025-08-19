from sqlalchemy.orm import Session
from typing import List, Optional

# Importamos el modelo de dominio
from src.domain.models.user_type import UserType

# Importamos el repositorio
from src.infrastructure.persistence.repositories.user_type_repository import UserTypeRepository

# Importamos los modelos de SQLAlchemy para las respuestas
from SQLALCHEMY_REGADIO.database.models.user_type import UserType as UserTypeModel

class UserTypeService:
    def __init__(self, db: Session):
        self.user_type_repo = UserTypeRepository(db)

    def get_all_user_types(self) -> List[UserTypeModel]:
        """Obtiene todos los tipos de usuario."""
        return self.user_type_repo.get_all()

    def get_user_type_by_id(self, user_type_id: int) -> Optional[UserTypeModel]:
        """Obtiene un tipo de usuario por su ID."""
        return self.user_type_repo.get_by_id(user_type_id)

    def create_user_type(self, name: str) -> UserTypeModel:
        """Crea un nuevo tipo de usuario."""
        new_user_type = UserType(name=name)
        return self.user_type_repo.create(new_user_type)

    def delete_user_type(self, user_type_id: int) -> bool:
        """Elimina un tipo de usuario por su ID."""
        return self.user_type_repo.delete_by_id(user_type_id)