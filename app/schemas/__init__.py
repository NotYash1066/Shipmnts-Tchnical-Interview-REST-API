"""Pydantic schemas for request/response validation.

Each endpoint should have a corresponding request schema (input)
and response schema (output) defined here.
"""

from app.schemas.user import CreateUserRequest, CreateUserResponse, BaseUser

from app.schemas.connection import SendConnectionRequest, SendConnectionResponse