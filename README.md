# Проект: Комплексная автоматизация тестирования веб-приложений SauceDemo (UI) и JSONPlaceholder (API)

## Описание
Проект представляет собой фреймворк для автоматизированного тестирования:
- **UI (Frontend):** тестирование сайта [SauceDemo](https://www.saucedemo.com/) с использованием паттерна Page Object.
- **API (Backend):** тестирование публичного API [JSONPlaceholder](https://jsonplaceholder.typicode.com/).

## Технологии
- Python 3.11
- Pytest (с плагинами `xdist`, `rerunfailures`, `allure-pytest`)
- Selenium WebDriver
- Requests (для API)
- Allure (отчетность)
- Docker
- Jenkins

## Структура проекта
- `pages/` — Page Object для UI-тестов
- `tests/` — UI и API тесты
- `conftest.py` — фикстуры (браузер, API-клиент)
- `api_wrapper.py` — обертка для API-запросов

## Как запустить
1. Установить зависимости:
   ```bash
   pip install -r requirements.txt
   
2. Запустить все тесты (с параллельностью и отчетом):
   ```bash
   pytest tests/ -v -n auto --alluredir=./allure-results

3. Посмотреть отчет:
   ```bash
   allure serve ./allure-results
   
4. Запуск в Docker:
   ```bash
   docker build -t aqa_project .
   docker run --rm aqa_project

