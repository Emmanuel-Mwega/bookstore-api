from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional
from pydantic import field_validator


class Book(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

    title: str = Field(index=True, min_length=2)
    author: str = Field(index=True, min_length=2)
    isbn: str = Field(unique=True, index=True)

    published_year: int

    price: float = Field(gt=0)
    stock: int = Field(default=0, ge=0)

    available: bool = True

    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    @field_validator("published_year")
    @classmethod
    def validate_year(cls, value):
        current_year = datetime.now().year
        if value < 1000 or value > current_year:
            raise ValueError(
                f"published_year must be between 1000 and {current_year}"
            )
        return value


class BookCreate(SQLModel):
    title: str = Field(min_length=2)
    author: str = Field(min_length=2)
    isbn: str
    published_year: int
    price: float = Field(gt=0)
    stock: int = Field(default=0, ge=0)
    available: bool = True


class BookUpdate(SQLModel):
    title: Optional[str] = None
    author: Optional[str] = None
    isbn: Optional[str] = None
    published_year: Optional[int] = None
    price: Optional[float] = Field(default=None, gt=0)
    stock: Optional[int] = Field(default=None, ge=0)
    available: Optional[bool] = None