from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.ID, "submit")
    SUCCESS_MSG = (By.TAG_NAME, "h1")

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        self.visit("https://practicetestautomation.com/practice-test-login/")

    def login(self, user, password):
        self.enter_text(self.USERNAME, user)
        self.enter_text(self.PASSWORD, password)
        self.click(self.LOGIN_BTN)

    def success_message(self):
        return self.get_text(self.SUCCESS_MSG)
