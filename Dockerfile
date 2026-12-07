FROM python:3.11-slim

WORKDIR /app

# Устанавливаем зависимости (с зеркалом для скорости)
COPY requirements.txt .
RUN pip install --no-cache-dir -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements.txt

# Копируем остальной код
COPY . .

# Запускаем тесты с генерацией Allure-отчета и перезапуском упавших тестов
CMD ["pytest", "tests/", "-v", "--alluredir=./allure-results", "--reruns", "2"]