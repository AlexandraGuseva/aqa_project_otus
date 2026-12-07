import requests
import allure

class ApiClient:
    def __init__(self, base_url):
        self.base_url = base_url

    @allure.step("GET запрос к {endpoint}")
    def get(self, endpoint, params=None):
        return requests.get(f"{self.base_url}{endpoint}", params=params)

    @allure.step("POST запрос к {endpoint}")
    def post(self, endpoint, json=None):
        return requests.post(f"{self.base_url}{endpoint}", json=json)

    @allure.step("PUT запрос к {endpoint}")
    def put(self, endpoint, json=None):
        return requests.put(f"{self.base_url}{endpoint}", json=json)

    @allure.step("DELETE запрос к {endpoint}")
    def delete(self, endpoint):
        return requests.delete(f"{self.base_url}{endpoint}")