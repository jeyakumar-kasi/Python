

import datetime as dt
from pydantic import BaseModel, Field


class SchemaBase(BaseModel):
    if hasattr(BaseModel, "model_validate"):
        model_config = {"from_attributes": True}
    else:
        class Config:
            orm_mode = True


class User(SchemaBase):
    user_id: int | None = None
    username: str
    email: str
    is_verified: bool = False
    created_at: dt.datetime
    updated_at: dt.datetime = Field(default_factory=lambda: dt.datetime.now(dt.timezone.utc))


class Book(SchemaBase):
    book_id: int | None = None
    book_name: str
    is_active: bool = False
    created_at: dt.datetime
    updated_at: dt.datetime = Field(default_factory=lambda: dt.datetime.now(dt.timezone.utc))
