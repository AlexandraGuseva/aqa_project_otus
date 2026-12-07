import allure
import pytest

@allure.feature("API: Посты")
@allure.title("Получение списка постов")
def test_get_posts(api_client):
    response = api_client.get("/posts")
    assert response.status_code == 200
    assert len(response.json()) == 100

@allure.feature("API: Посты")
@allure.title("Получение одного поста")
@pytest.mark.parametrize("post_id", [1, 2, 3, 4, 5])
def test_get_single_post(api_client, post_id):
    response = api_client.get(f"/posts/{post_id}")
    assert response.status_code == 200
    assert response.json()['id'] == post_id

@allure.feature("API: Посты")
@allure.title("Создание поста")
@pytest.mark.parametrize("title, body, user_id", [
    ("Title 1", "Body 1", 1),
    ("Title 2", "Body 2", 2),
    ("Title 3", "Body 3", 3),
])
def test_create_post(api_client, title, body, user_id):
    payload = {"title": title, "body": body, "userId": user_id}
    response = api_client.post("/posts", json=payload)
    assert response.status_code == 201
    assert response.json()['title'] == title

@allure.feature("API: Посты")
@allure.title("Обновление поста")
def test_update_post(api_client):
    payload = {"id": 1, "title": "Updated", "body": "Updated body", "userId": 1}
    response = api_client.put("/posts/1", json=payload)
    assert response.status_code == 200
    assert response.json()['title'] == "Updated"

@allure.feature("API: Посты")
@allure.title("Удаление поста")
def test_delete_post(api_client):
    response = api_client.delete("/posts/1")
    assert response.status_code == 200

@allure.feature("API: Пользователи")
@allure.title("Получение пользователей")
def test_get_users(api_client):
    response = api_client.get("/users")
    assert response.status_code == 200
    assert len(response.json()) == 10

@allure.feature("API: Комментарии")
@allure.title("Получение комментариев к посту")
def test_get_comments(api_client):
    response = api_client.get("/posts/1/comments")
    assert response.status_code == 200
    assert len(response.json()) > 0