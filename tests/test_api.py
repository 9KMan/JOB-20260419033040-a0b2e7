import pytest
from app import create_app, db
from app.models import UserInput

@pytest.fixture
def app():
    app = create_app({
        'SQLALCHEMY_DATABASE_URI': 'sqlite:///:memory:',
        'TESTING': True
    })
    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()

def test_health(client):
    res = client.get('/health')
    assert res.status_code == 200
    assert res.json['status'] == 'healthy'

def test_list_inputs_empty(client):
    res = client.get('/api/inputs')
    assert res.status_code == 200
    assert res.json == []

def test_create_input(client):
    data = {'title': 'Test', 'content': 'Test content', 'input_type': 'text'}
    res = client.post('/api/inputs', json=data, content_type='application/json')
    assert res.status_code == 201
    assert res.json['title'] == 'Test'
    assert res.json['id'] == 1

def test_create_input_missing_fields(client):
    data = {'title': 'Test'}
    res = client.post('/api/inputs', json=data, content_type='application/json')
    assert res.status_code == 400

def test_get_input(client):
    data = {'title': 'Test', 'content': 'Test content', 'input_type': 'text'}
    client.post('/api/inputs', json=data, content_type='application/json')
    res = client.get('/api/inputs/1')
    assert res.status_code == 200
    assert res.json['title'] == 'Test'

def test_update_input(client):
    data = {'title': 'Test', 'content': 'Test content', 'input_type': 'text'}
    client.post('/api/inputs', json=data, content_type='application/json')
    res = client.put('/api/inputs/1', json={'status': 'completed'})
    assert res.status_code == 200
    assert res.json['status'] == 'completed'

def test_delete_input(client):
    data = {'title': 'Test', 'content': 'Test content', 'input_type': 'text'}
    client.post('/api/inputs', json=data, content_type='application/json')
    res = client.delete('/api/inputs/1')
    assert res.status_code == 200
    res = client.get('/api/inputs/1')
    assert res.status_code == 404

def test_search_inputs(client):
    client.post('/api/inputs', json={'title': 'A', 'content': 'apple', 'input_type': 'text'})
    client.post('/api/inputs', json={'title': 'B', 'content': 'banana', 'input_type': 'form'})
    res = client.get('/api/inputs/search?q=apple')
    assert len(res.json) == 1
    assert res.json[0]['title'] == 'A'
