from pydantic import BaseModel
from pydantic import ConfigDict
from sqlalchemy import UniqueConstraint
from sqlalchemy.orm import Mapped, MappedColumn


class UserBase(BaseModel):
    username: str
    foo: int
    bar: int


class UserCreate(UserBase):
    pass


class UserRead(UserBase):
    id: int
