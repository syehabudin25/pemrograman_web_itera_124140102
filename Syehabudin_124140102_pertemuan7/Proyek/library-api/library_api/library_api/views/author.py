from marshmallow import ValidationError
from pyramid.httpexceptions import HTTPBadRequest, HTTPNoContent, HTTPNotFound
from pyramid.view import view_config

from ..schemas.author import AuthorSchema, AuthorUpdateSchema
from ..services.author import AuthorService


def _json_body(request):
    try:
        return request.json_body
    except ValueError:
        raise HTTPBadRequest(json={'errors': {'body': ['Invalid JSON payload']}})


def _get_author_or_404(request):
    author = AuthorService.get_by_id(request.dbsession, int(request.matchdict['id']))
    if not author:
        raise HTTPNotFound(json={'errors': 'Author not found'})
    return author


@view_config(route_name='api_v1.authors', request_method='GET', renderer='json')
def get_authors(request):
    return AuthorSchema(many=True).dump(AuthorService.get_all(request.dbsession))


@view_config(route_name='api_v1.authors', request_method='POST', renderer='json')
def create_author(request):
    try:
        data = AuthorSchema().load(_json_body(request))
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})

    if AuthorService.get_by_email(request.dbsession, data['email']):
        raise HTTPBadRequest(
            json={'errors': {'email': ['Author with this email already exists']}}
        )

    author = AuthorService.create(request.dbsession, data)
    request.response.status = 201
    return AuthorSchema().dump(author)


@view_config(route_name='api_v1.author', request_method='GET', renderer='json')
def get_author(request):
    return AuthorSchema().dump(_get_author_or_404(request))


@view_config(route_name='api_v1.author', request_method='PUT', renderer='json')
def update_author(request):
    author = _get_author_or_404(request)
    try:
        data = AuthorUpdateSchema().load(_json_body(request))
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})

    if 'email' in data:
        existing = AuthorService.get_by_email(request.dbsession, data['email'])
        if existing and existing.id != author.id:
            raise HTTPBadRequest(
                json={'errors': {'email': ['Author with this email already exists']}}
            )

    return AuthorSchema().dump(AuthorService.update(request.dbsession, author, data))


@view_config(route_name='api_v1.author', request_method='DELETE')
def delete_author(request):
    author = _get_author_or_404(request)
    AuthorService.delete(request.dbsession, author)
    return HTTPNoContent()