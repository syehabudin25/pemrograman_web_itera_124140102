from ..models.author import Author


class AuthorService:
    @staticmethod
    def get_all(dbsession):
        return dbsession.query(Author).order_by(Author.id).all()

    @staticmethod
    def get_by_id(dbsession, author_id):
        return dbsession.get(Author, author_id)

    @staticmethod
    def get_by_email(dbsession, email):
        return dbsession.query(Author).filter(Author.email == email).first()

    @staticmethod
    def create(dbsession, data):
        author = Author(**data)
        dbsession.add(author)
        dbsession.flush()
        return author

    @staticmethod
    def update(dbsession, author, data):
        for field, value in data.items():
            setattr(author, field, value)
        dbsession.flush()
        return author

    @staticmethod
    def delete(dbsession, author):
        dbsession.delete(author)
        dbsession.flush()