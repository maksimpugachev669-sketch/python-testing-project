# Файл: test_api.py
import requests
import pytest

# Используем публичный тестовый API - JSONPlaceholder
BASE_URL = "https://jsonplaceholder.typicode.com"


class TestAPI:
    """Тесты для REST API"""

    def test_get_post(self):
        """Тест: получение одного поста (GET)"""
        response = requests.get(f"{BASE_URL}/posts/1")

        assert response.status_code == 200
        assert response.json()["id"] == 1
        assert "userId" in response.json()
        assert "title" in response.json()
        assert "body" in response.json()

    def test_get_all_posts(self):
        """Тест: получение всех постов"""
        response = requests.get(f"{BASE_URL}/posts")

        assert response.status_code == 200
        assert len(response.json()) == 100  # JSONPlaceholder возвращает 100 постов

    def test_create_post(self):
        """Тест: создание нового поста (POST)"""
        new_post = {
            "title": "foo",
            "body": "bar",
            "userId": 1
        }

        response = requests.post(f"{BASE_URL}/posts", json=new_post)

        assert response.status_code == 201  # 201 = Created
        assert response.json()["title"] == "foo"
        assert response.json()["id"] == 101  # Новый ID

    def test_update_post(self):
        """Тест: обновление поста (PUT)"""
        updated_data = {
            "id": 1,
            "title": "updated title",
            "body": "updated body",
            "userId": 1
        }

        response = requests.put(f"{BASE_URL}/posts/1", json=updated_data)

        assert response.status_code == 200
        assert response.json()["title"] == "updated title"

    def test_delete_post(self):
        """Тест: удаление поста (DELETE)"""
        response = requests.delete(f"{BASE_URL}/posts/1")

        assert response.status_code == 200  # или 204 No Content

    def test_get_not_found(self):
        """Тест: получение несуществующего ресурса"""
        response = requests.get(f"{BASE_URL}/posts/99999")

        assert response.status_code == 404

    def test_get_users(self):
        """Тест: получение списка пользователей"""
        response = requests.get(f"{BASE_URL}/users")

        assert response.status_code == 200
        assert isinstance(response.json(), list)
        assert len(response.json()) > 0