def _make_author(testapp, email='andrea@mail.com'):
    res = testapp.post_json(
        '/api/v1/authors',
        {'name': 'Andrea Hirata', 'email': email},
        status=201,
    )
    return res.json


def test_create_and_list_authors(testapp):
    author = _make_author(testapp)
    assert author['name'] == 'Andrea Hirata'

    res = testapp.get('/api/v1/authors', status=200)
    assert len(res.json) == 1
    assert res.json[0]['books'] == []


def test_duplicate_author_email_rejected(testapp):
    _make_author(testapp)
    testapp.post_json(
        '/api/v1/authors',
        {'name': 'Orang Lain', 'email': 'andrea@mail.com'},
        status=400,
    )


def test_create_book_and_get_detail(testapp):
    author = _make_author(testapp)
    res = testapp.post_json(
        '/api/v1/books',
        {'title': 'Laskar Pelangi', 'isbn': '9789793062792',
         'price': 85000, 'author_id': author['id']},
        status=201,
    )
    book_id = res.json['id']

    detail = testapp.get(f'/api/v1/books/{book_id}', status=200)
    assert detail.json['title'] == 'Laskar Pelangi'
    assert detail.json['author_id'] == author['id']


def test_create_book_invalid_author(testapp):
    testapp.post_json(
        '/api/v1/books',
        {'title': 'Buku X', 'isbn': '12345678', 'price': 10, 'author_id': 999},
        status=400,
    )


def test_update_and_delete_book(testapp):
    author = _make_author(testapp)
    res = testapp.post_json(
        '/api/v1/books',
        {'title': 'Bumi', 'isbn': '9786020332956',
         'price': 90000, 'author_id': author['id']},
        status=201,
    )
    book_id = res.json['id']

    upd = testapp.put_json(f'/api/v1/books/{book_id}', {'price': 95000}, status=200)
    assert upd.json['price'] == 95000

    testapp.delete(f'/api/v1/books/{book_id}', status=204)
    testapp.get(f'/api/v1/books/{book_id}', status=404)