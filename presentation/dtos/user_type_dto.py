from pydantic import BaseModel
from typing import Optional, List

class UserTypeBase(BaseModel):
    """Esquema base para la creación y actualización de un tipo de usuario."""
    name: str

class UserTypeCreateDTO(UserTypeBase):
    """
    Esquema para crear un nuevo tipo de usuario.
    Hereda de UserTypeBase.
    """
    pass

class UserTypeDTO(UserTypeBase):
    """
    Esquema para la representación de un tipo de usuario en la API.
    Incluye el ID de la base de datos.
    """
    id: int

    class Config:
        orm_mode = True