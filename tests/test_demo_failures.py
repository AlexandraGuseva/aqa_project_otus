import pytest

# 1. Падающий тест (проверка assert)
@pytest.mark.flaky(reruns=0)
def test_failed_demonstration():
    """Этот тест специально падает, чтобы показать работу Allure."""
    assert 1 == 2, "Этот тест упал специально для демонстрации"

# 2. Тест, который падает в фикстуре (на этапе подготовки)
@pytest.fixture
def broken_fixture():
    raise Exception("Ошибка при подготовке данных (фикстура сломалась)")

@pytest.mark.flaky(reruns=0)
def test_failed_in_fixture(broken_fixture):
    """Этот тест не дойдет до выполнения, тк упадет фикстура."""
    pass