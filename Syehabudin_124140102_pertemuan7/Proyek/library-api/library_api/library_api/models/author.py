from sqlalchemy import Column, String
from sqlalchemy.orm import relationship

from .base import BaseModel


class Author(BaseModel):
    __tablename__ = 'authors'

    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)

    books = relationship(
        'Book',
        back_populates='author',
        cascade='all, delete-orphan',
    )

    def __repr__(self):
        return f"<Author(name='{self.name}')>"