from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CheckoutPage(BasePage):
    NAME_INPUT = (By.ID, "name")
    CARD_INPUT = (By.ID, "card")
    PURCHASE_BTN = (By.XPATH, "//button[text()='Purchase']")
    SUCCESS_MSG = (By.XPATH, "//h2[text()='Thank you for your purchase!']")
    OK_BTN = (By.CLASS_NAME, "confirm")

    def fill_payment_info(self, name, card):
        self.input_text(self.NAME_INPUT, name)
        self.input_text(self.CARD_INPUT, card)

    def click_purchase(self):
        self.click(self.PURCHASE_BTN)
    
    def is_purchase_success(self):
        return "Thank you" in self.get_text(self.SUCCESS_MSG)