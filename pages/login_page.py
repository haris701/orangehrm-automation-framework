from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):

    username = (By.XPATH, "//input[@name='username']")
    password = (By.XPATH, "//input[@name='password']")
    # login_btn = (By.CSS_SELECTOR, "#app > div.orangehrm-login-layout > div > div.orangehrm-login-container > div > div.orangehrm-login-slot > div.orangehrm-login-form > form > div.oxd-form-actions.orangehrm-login-action > button")
    login_btn = (By.XPATH, "//button[contains(@class,'orangehrm-login-button')]")
    dashboard_header = (By.XPATH, "//h6[text()='Dashboard']")
    error_msg = (By.CSS_SELECTOR, ".oxd-alert-content.oxd-alert-content--error")
    required_msg = (By.XPATH, "//span[text()='Required']")

    def login(self, user, pwd):
        self.type(self.username, user)
        self.type(self.password, pwd)
        self.click(self.login_btn)

    def get_dashboard_text(self):
        return self.get_text(self.dashboard_header)

    def get_error_message(self):
        return self.get_text(self.error_msg)

    def get_required_message(self):
        return self.get_text(self.required_msg)
