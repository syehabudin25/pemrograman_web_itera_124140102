from marshmallow import ValidationError
from pyramid.httpexceptions import HTTPBadRequest, HTTPNoContent, HTTPNotFound
from pyramid.view import view_config

from ..schemas.book import BookSchema, BookUpdateSchema
from ..services.book import BookService


def _json_body(request):
    try:
        return request.json_body
    except ValueError:
        raise HTTPBadRequest(json={'errors': {'body': ['Invalid JSON payload']}})


def _get_book_or_404(request):
    book = BookService.get_by_id(request.dbsession, int(request.matchdict['id']))
    if not book:
        raise HTTPNotFound(json={'errors': 'Book not found'})
    return book


@view_config(route_name='api_v1.books', request_method='GET', renderer='json')
def get_books(request):
    return BookSchema(many=True).dump(BookService.get_all(request.dbsession))


@view_config(route_name='api_v1.books', request_method='POST', renderer='json')
def create_book(request):
    try:
        data = BookSchema().load(_json_body(request))
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})

    if not BookService.author_exists(request.dbsession, data['author_id']):
        raise HTTPBadRequest(json={'errors': {'author_id': ['Author does not exist']}})

    if BookService.get_by_isbn(request.dbsession, data['isbn']):
        raise HTTPBadRequest(
            json={'errors': {'isbn': ['Book with this ISBN already exists']}}
        )

    book = BookService.create(request.dbsession, data)
    request.response.status = 201
    return BookSchema().dump(book)


@view_config(route_name='api_v1.book', request_method='GET', renderer='json')
def get_book(request):
    return BookSchema().dump(_get_book_or_404(request))


@view_config(route_name='api_v1.book', request_method='PUT', renderer='json')
def update_book(request):
    book = _get_book_or_404(request)
    try:
        data = BookUpdateSchema().load(_json_body(request))
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})
    return BookSchema().dump(BookService.update(request.dbsession, book, data))


@view_config(route_name='api_v1.book', request_method='DELETE')
def delete_book(request):
    book = _get_book_or_404(request)
    BookService.delete(request.dbsession, book)
    return HTTPNoContent()