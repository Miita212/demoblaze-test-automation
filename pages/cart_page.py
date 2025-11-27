from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CartPage(BasePage):
    PLACE_ORDER_BTN = (By.XPATH, "//button[text()='Place Order']")
    FIRST_PRODUCT_ROW = (By.XPATH, "//tbody/tr[1]/td[2]")

    def get_first_product_name(self):
        return self.get_text(self.FIRST_PRODUCT_ROW)

    def click_place_order(self):
        self.click(self.PLACE_ORDER_BTN)