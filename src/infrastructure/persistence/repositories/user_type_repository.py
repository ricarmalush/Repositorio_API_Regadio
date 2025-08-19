from sqlalchemy.orm import Session
from sqlalchemy import select
from typing import List, Optional

# Importamos el modelo de SQLAlchemy de tu otro proyecto
from SQLALCHEMY_REGADIO.database.models.user_type import UserType as UserTypeModel

# Importamos el modelo de dominio de tu API
from src.domain.models.user_type import UserType

class UserTypeRepository:
    """Repositorio que maneja las operaciones de persistencia de UserType."""
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, user_type_id: int) -> Optional[UserTypeModel]:
        """Obtiene un tipo de usuario por su ID."""
        return self.db.get(UserTypeModel, user_type_id)

    def get_all(self) -> List[UserTypeModel]:
        """Obtiene una lista de todos los tipos de usuario."""
        return self.db.scalars(select(UserTypeModel)).all()

    def create(self, user_type: UserType) -> UserTypeModel:
        """Crea un nuevo tipo de usuario en la base de datos."""
        db_user_type = UserTypeModel(name=user_type.name)
        self.db.add(db_user_type)
        self.db.commit()
        self.db.refresh(db_user_type)
        return db_user_type

    def delete_by_id(self, user_type_id: int) -> bool:
        """Elimina un tipo de usuario por su ID."""
        db_user_type = self.get_by_id(user_type_id)
        if db_user_type:
            self.db.delete(db_user_type)
            self.db.commit()
            return True
        return False