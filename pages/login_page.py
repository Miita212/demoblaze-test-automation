from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    USERNAME_INPUT = (By.ID, "loginusername")
    PASSWORD_INPUT = (By.ID, "loginpassword")
    LOGIN_BTN = (By.XPATH, "//button[text()='Log in']")
    WELCOME_MSG = (By.ID, "nameofuser")

    def login(self, username, password):
        self.input_text(self.USERNAME_INPUT, username)
        self.input_text(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BTN)

    def get_welcome_message(self):
        return self.get_text(self.WELCOME_MSG)