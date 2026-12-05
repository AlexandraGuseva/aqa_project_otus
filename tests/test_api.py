import allure
import requests
import pytest

BASE_API_URL = "https://jsonplaceholder.typicode.com"

@allure.feature("API: Посты")
@allure.title("Получение списка постов")
def test_get_posts():
    response = requests.get(f"{BASE_API_URL}/posts")
    assert response.status_code == 200
    assert len(response.json()) == 100

@allure.feature("API: Посты")
@allure.title("Получение одного поста")
@pytest.mark.parametrize("post_id", [1, 2, 3, 4, 5])
def test_get_single_post(post_id):
    response = requests.get(f"{BASE_API_URL}/posts/{post_id}")
    assert response.status_code == 200
    assert response.json()['id'] == post_id

@allure.feature("API: Посты")
@allure.title("Создание поста")
@pytest.mark.parametrize("title, body, user_id", [
    ("Title 1", "Body 1", 1),
    ("Title 2", "Body 2", 2),
    ("Title 3", "Body 3", 3),
])
def test_create_post(title, body, user_id):
    payload = {"title": title, "body": body, "userId": user_id}
    response = requests.post(f"{BASE_API_URL}/posts", json=payload)
    assert response.status_code == 201
    assert response.json()['title'] == title

@allure.feature("API: Посты")
@allure.title("Обновление поста")
def test_update_post():
    payload = {"id": 1, "title": "Updated", "body": "Updated body", "userId": 1}
    response = requests.put(f"{BASE_API_URL}/posts/1", json=payload)
    assert response.status_code == 200
    assert response.json()['title'] == "Updated"

@allure.feature("API: Посты")
@allure.title("Удаление поста")
def test_delete_post():
    response = requests.delete(f"{BASE_API_URL}/posts/1")
    assert response.status_code == 200 # У jsonplaceholder удаление возвращает 200

@allure.feature("API: Пользователи")
@allure.title("Получение пользователей")
def test_get_users():
    response = requests.get(f"{BASE_API_URL}/users")
    assert response.status_code == 200
    assert len(response.json()) == 10

@allure.feature("API: Комментарии")
@allure.title("Получение комментариев к посту")
def test_get_comments():
    response = requests.get(f"{BASE_API_URL}/posts/1/comments")
    assert response.status_code == 200
    assert len(response.json()) > 0