from datetime import datetime

from pydantic import BaseConfig, Field

class SendConnectionRequest(BaseConfig):
    toUserId: str = Field(..., min_length=2, max_length=255)

class SendConnectionResponse(BaseConfig):
    id: str = Field(...)
    fromUserId: str = Field(...)
    toUserId: str = Field(...)

class ConnectionAccepted(BaseConfig):
    id: str = Field(...)
    fromUserId: str = Field(...)
    toUserId: str = Field(...)
    state: str = Field(...)
    createdAt: datetime = Field(...)
    acceptedAt: datetime = Field(...)

