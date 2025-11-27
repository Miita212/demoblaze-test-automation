from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class HomePage(BasePage):
    """메인 홈페이지의 요소와 동작을 정의합니다."""
    
    # Locators (요소 위치)
    SIGNUP_LINK = (By.ID, "signin2")
    LOGIN_LINK = (By.ID, "login2")
    CART_LINK = (By.ID, "cartur")
    PRODUCT_LINK = (By.LINK_TEXT, "Samsung galaxy s6")
    ADD_TO_CART_BTN = (By.XPATH, "//a[text()='Add to cart']")

    def go_to_home(self):
        self.driver.get("https://demoblaze.com/index.html")

    def click_signup(self):
        self.click(self.SIGNUP_LINK)

    def click_login(self):
        self.click(self.LOGIN_LINK)
    
    def click_cart(self):
        self.click(self.CART_LINK)

    def select_product(self):
        self.click(self.PRODUCT_LINK)

    def add_product_to_cart(self):
        self.click(self.ADD_TO_CART_BTN)