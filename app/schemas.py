
from pydantic import BaseModel, ConfigDict, Field, EmailStr
from typing import Optional


# =========================
# TODO SCHEMAS
# =========================

class TodoCreate(BaseModel):
    title: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Todo title"
    )

    description: Optional[str] = Field(
        default=None,
        max_length=500
    )


class TodoUpdate(BaseModel):
    title: str = Field(
        ...,
        min_length=1,
        max_length=100
    )

    description: Optional[str] = Field(
        default=None,
        max_length=500
    )

    completed: bool


class TodoPatch(BaseModel):
    title: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=100
    )

    description: Optional[str] = Field(
        default=None,
        max_length=500
    )

    completed: Optional[bool] = None


class TodoResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    completed: bool
    user_id: Optional[int]

    model_config = ConfigDict(from_attributes=True)


# =========================
# USER SCHEMAS
# =========================

class UserCreate(BaseModel):
    username: str = Field(
        ...,
        min_length=3,
        max_length=50
    )

    email: EmailStr

    password: str = Field(
        ...,
        min_length=8,
        max_length=100
    )


class UserLogin(BaseModel):
    username: str
    password: str


class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    is_active: bool

    model_config = ConfigDict(from_attributes=True)
