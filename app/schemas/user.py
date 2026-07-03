
from pydantic import BaseConfig, Field

class CreateUserRequest(BaseConfig):
    name: str = Field(..., min_length=2, max_length=255)
    email: str = Field(..., min_length=5, max_length=255)

class BaseUser(BaseConfig):
    id: str = Field(...)
    name: str = Field(..., min_length=2, max_length=255)
    email: str = Field(..., min_length=5, max_length=255)

class CreateUserResponse(BaseUser):

    pass

