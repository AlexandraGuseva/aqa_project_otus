from pages.base_page import BasePage
from selenium.webdriver.common.by import By


class InventoryPage(BasePage):
    TITLE = (By.CLASS_NAME, "title")
    ADD_TO_CART_BTN = (By.XPATH, "//button[text()='Add to cart']")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    def is_opened(self):
        return self.find(self.TITLE).text == "Products"

    def add_first_item_to_cart(self):
        self.click(self.ADD_TO_CART_BTN)

    def get_cart_count(self):
        return self.find(self.CART_BADGE).text