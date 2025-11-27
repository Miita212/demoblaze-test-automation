from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class SignupPage(BasePage):
    USERNAME_INPUT = (By.ID, "sign-username")
    PASSWORD_INPUT = (By.ID, "sign-password")
    SIGNUP_BTN = (By.XPATH, "//button[text()='Sign up']")

    def sign_up(self, username, password):
        self.input_text(self.USERNAME_INPUT, username)
        self.input_text(self.PASSWORD_INPUT, password)
        self.click(self.SIGNUP_BTN)