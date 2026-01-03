from dependency_injector.wiring import inject, Provide
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, EmailStr, Field
from starlette import status

from containers import Container
from user.application.user_service import UserService
from user.domain.exceptions import UserAlreadyExistsException

router = APIRouter(prefix="/users", tags=["users"])


class CreateUserBody(BaseModel):
    name: str = Field(..., min_length=1, max_length=32)
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=100)

class UpdateUser(BaseModel):
    name: str | None = None
    password: str | None = None

@router.post("", status_code=status.HTTP_201_CREATED)
@inject
def create_user(user: CreateUserBody,
                user_service: UserService = Depends(Provide[Container.user_service]),
                # user_service = Depends(Provide["user_service"])
                ):
    try:
        created_user = user_service.create_user(name=user.name, email=user.email, password=user.password)
        return created_user
    except UserAlreadyExistsException as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))

@router.put("/{user_id}")
@inject
def update_user(user_id: str,
                user: UpdateUser,
                user_service: UserService = Depends(Provide[Container.user_service]),
                ):
    updated_user = user_service.update_user(user_id=user_id, name=user.name, password=user.password)
    return updated_user