from sqlalchemy import Column, String, Float, Integer, ForeignKey
from sqlalchemy.orm import relationship

from .base import BaseModel


class Book(BaseModel):
    __tablename__ = 'books'

    title = Column(String(150), nullable=False, index=True)
    isbn = Column(String(20), unique=True, nullable=False)
    price = Column(Float, nullable=False)
    author_id = Column(Integer, ForeignKey('authors.id'), nullable=False)

    author = relationship('Author', back_populates='books')

    def __repr__(self):
        return f"<Book(title='{self.title}')>"