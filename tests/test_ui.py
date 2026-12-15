import allure
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

BASE_URL = "https://www.saucedemo.com/"


@allure.feature("UI: Авторизация")
@allure.title("Успешный вход в систему")
def test_successful_login(browser):
    page = LoginPage(browser)
    page.open(BASE_URL)
    page.login("standard_user", "secret_sauce")

    import time
    time.sleep(2)

    inventory_page = InventoryPage(browser)
    assert inventory_page.is_opened(), "Не открылась страница товаров"


@allure.feature("UI: Корзина")
@allure.title("Добавление товара в корзину")
def test_add_to_cart(browser):
    page = LoginPage(browser)
    page.open(BASE_URL)
    page.login("standard_user", "secret_sauce")

    inv_page = InventoryPage(browser)
    inv_page.add_first_item_to_cart()
    assert inv_page.get_cart_count() == "1", "Товар не добавился в корзину"


@allure.feature("UI: Авторизация")
@allure.title("Негативный тест: неверный пароль")
def test_invalid_login(browser):
    page = LoginPage(browser)
    page.open(BASE_URL)
    page.login("standard_user", "wrong_password")

    # Ищем элемент с ошибкой
    error_msg = browser.find_element(By.CSS_SELECTOR, "h3[data-test='error']")
    assert "Username and password do not match" in error_msg.text


@allure.feature("UI: Каталог")
@allure.title("Проверка сортировки товаров по цене (от низкой к высокой)")
def test_sort_by_price_low_to_high(browser):
    page = LoginPage(browser)
    page.open(BASE_URL)
    page.login("standard_user", "secret_sauce")

    # Выбираем сортировку
    from selenium.webdriver.support.ui import Select
    select = Select(browser.find_element(By.CLASS_NAME, "product_sort_container"))
    select.select_by_value("lohi")

    # Проверяем, что первая цена меньше второй (базовая проверка)
    prices = browser.find_elements(By.CLASS_NAME, "inventory_item_price")
    first_price = float(prices[0].text.replace("$", ""))
    second_price = float(prices[1].text.replace("$", ""))
    assert first_price <= second_price


@allure.feature("UI: Корзина")
@allure.title("Удаление товара из корзины")
def test_remove_from_cart(browser):
    page = LoginPage(browser)
    page.open(BASE_URL)
    page.login("standard_user", "secret_sauce")

    inv_page = InventoryPage(browser)
    inv_page.add_first_item_to_cart()

    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    import time

    # Переходим в корзину
    browser.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    # Ждем появления кнопки Remove (до 15 секунд)
    wait = WebDriverWait(browser, 20)
    remove_btn = wait.until(EC.presence_of_element_located((By.ID, "remove-sauce-labs-backpack")))
    browser.execute_script("arguments[0].click();", remove_btn)

    # Проверяем, что корзина пуста
    assert len(browser.find_elements(By.CLASS_NAME, "shopping_cart_badge")) == 0


@allure.feature("UI: Навигация")
@allure.title("Открытие страницы с информацией о товаре")
def test_open_item_details(browser):
    page = LoginPage(browser)
    page.open(BASE_URL)
    page.login("standard_user", "secret_sauce")

    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC

    # Ждем, пока загрузятся товары (до 15 секунд)
    wait = WebDriverWait(browser, 15)
    item_name = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "inventory_item_name")))
    item_name.click()

    # Проверяем, что открылась карточка товара
    back_btn = wait.until(EC.presence_of_element_located((By.ID, "back-to-products")))
    assert back_btn.is_displayed()


@allure.feature("UI: Авторизация")
@allure.title("Выход из системы")
def test_logout(browser):
    page = LoginPage(browser)
    page.open(BASE_URL)
    page.login("standard_user", "secret_sauce")

    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    import time

    # Ждем, пока загрузится страница, и открываем меню
    wait = WebDriverWait(browser, 10)
    menu_btn = wait.until(EC.element_to_be_clickable((By.ID, "react-burger-menu-btn")))
    menu_btn.click()

    time.sleep(1)  # Ждем анимации меню

    logout_link = wait.until(EC.element_to_be_clickable((By.ID, "logout_sidebar_link")))
    logout_link.click()

    # Проверяем, что вернулись на страницу логина
    assert wait.until(EC.presence_of_element_located((By.ID, "login-button"))).is_displayed()


@allure.feature("UI: Авторизация")
@allure.title("Блокировка заблокированного пользователя")
def test_locked_out_user(browser):
    page = LoginPage(browser)
    page.open(BASE_URL)
    page.login("locked_out_user", "secret_sauce")

    error_msg = browser.find_element(By.CSS_SELECTOR, "h3[data-test='error']")
    assert "Sorry, this user has been locked out" in error_msg.text


@allure.feature("UI: Каталог")
@allure.title("Проверка сортировки по имени (Z to A)")
def test_sort_by_name_z_to_a(browser):
    page = LoginPage(browser)
    page.open(BASE_URL)
    page.login("standard_user", "secret_sauce")

    from selenium.webdriver.support.ui import Select
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC

    # Ждем, пока появится выпадающий список сортировки
    wait = WebDriverWait(browser, 10)
    sort_container = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "product_sort_container")))

    select = Select(sort_container)
    select.select_by_value("za")

    # Ждем, пока список пересортируется
    import time;
    time.sleep(1)
    names = browser.find_elements(By.CLASS_NAME, "inventory_item_name")
    assert names[0].text >= names[1].text


@allure.feature("UI: Корзина")
@allure.title("Проверка пустой корзины")
def test_empty_cart(browser):
    page = LoginPage(browser)
    page.open(BASE_URL)
    page.login("standard_user", "secret_sauce")

    # Переходим в корзину
    browser.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    # Проверяем, что товаров нет
    items = browser.find_elements(By.CLASS_NAME, "cart_item")
    assert len(items) == 0