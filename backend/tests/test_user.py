from fastapi.testclient import TestClient

from user_backend.__main__ import app

client = TestClient(app)

# Существующие в БД пользователи
users = [
    {
        'id': 1,
        'name': 'Ivan Ivanov',
        'age': 25,
        'male': True,
    },
    {
        'id': 2,
        'name': 'Petr Petrov',
        'age': 30,
        'male': True,
    }
]

def test_get_existed_user():
    """Получение существующего пользователя"""
    response = client.get(f"/api/v1/users/{users[0]['id']}")
    assert response.status_code == 200
    assert response.json() == users[0]

def test_get_unexisted_user():
    """Получение несуществующего пользователя"""
    response = client.get("/api/v1/users/-1")
    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}

def test_create_user_with_valid_data():
    """Создание пользователя с корректными данными"""
    response = client.post("/api/v1/users/", json={"name": "New User", "age": 20, "male": True})
    assert response.status_code == 201
    assert response.json() == 3

def test_create_user_with_invalid_data():
    """Создание пользователя без обязательного поля name"""
    response = client.post("/api/v1/users/", json={"age": 20, "male": True})
    assert response.status_code == 422

def test_update_user_name():
    """Изменение имени пользователя"""
    response = client.put(f"/api/v1/users/{users[1]['id']}", json={"name": "Petr Sidorov"})
    assert response.status_code == 204

    response = client.get(f"/api/v1/users/{users[1]['id']}")
    assert response.status_code == 200
    assert response.json() == {
        "id": 2,
        "name": "Petr Sidorov",
        "age": users[1]["age"],
        "male": users[1]["male"],
    }

def test_delete_user():
    """Удаление пользователя"""
    response = client.delete("/api/v1/users", params={"user_id": 3})
    assert response.status_code == 204

    response = client.get("/api/v1/users/3")
    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}
