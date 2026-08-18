from app import app


def test_validacao_route_and_form():
    client = app.test_client()

    response = client.get('/validacao')
    assert response.status_code == 200
    assert b'Nome' in response.data
    assert b'Sobrenome' in response.data
    assert b'Idade' in response.data

    response = client.post('/validacao', data={
        'nome': 'Ana',
        'sobrenome': 'Silva',
        'idade': '20'
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b'Ana' in response.data
    assert b'Pode votar: Sim' in response.data
    assert b'Pode dirigir: Sim' in response.data
