# src.presentation.api.endpoints.user_type

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
# Importamos los DTOs

from presentation.dtos.user_type_dto import UserTypeCreateDTO, UserTypeDTO

# Importamos el servicio de lógica de negocio
from src.application.services.user_type_service import UserTypeService

# Creamos una dependencia para la sesión de la base de datos
from SQLALCHEMY_REGADIO.database import get_db

router = APIRouter()

@router.get("/", response_model=List[UserTypeDTO])
def read_user_types(service: UserTypeService = Depends(UserTypeService)):
    return service.get_all_user_types()

@router.get("/{user_type_id}", response_model=UserTypeDTO)
def read_user_type_by_id(user_type_id: int, service: UserTypeService = Depends(UserTypeService)):
    user_type = service.get_user_type_by_id(user_type_id)
    if not user_type:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tipo de usuario no encontrado")
    return user_type

@router.post("/", response_model=UserTypeDTO, status_code=status.HTTP_201_CREATED)
def create_user_type(user_type_data: UserTypeCreateDTO, service: UserTypeService = Depends(UserTypeService)):
    return service.create_user_type(name=user_type_data.name)

@router.delete("/{user_type_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user_type(user_type_id: int, service: UserTypeService = Depends(UserTypeService)):
    if not service.delete_user_type(user_type_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tipo de usuario no encontrado")
    return