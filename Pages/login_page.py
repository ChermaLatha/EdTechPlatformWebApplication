from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class LoginPage:

    URL = "https://www.guvi.in/sign-in/"

    # Locators
    EMAIL_INPUT = (By.ID, "email")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-btn")
    PROFILE_ICON = (By.XPATH, "//img[@alt='Profile']")
    ERROR_MESSAGE = (By.XPATH,"//div[normalize-space()='Incorrect Email or Password']")
    LOGOUT_BUTTON = (By.XPATH,"//div[@id='signout']")
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def enter_email(self, email):
        element = self.wait.until(
            EC.visibility_of_element_located(self.EMAIL_INPUT)
        )
        element.clear()
        element.send_keys(email)

    def enter_password(self, password):
        element = self.wait.until(
            EC.visibility_of_element_located(self.PASSWORD_INPUT)
        )
        element.clear()
        element.send_keys(password)

    def click_login(self):
        self.wait.until(
            EC.element_to_be_clickable(self.LOGIN_BUTTON)
        ).click()

    def login(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login()

    def is_login_page_loaded(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.EMAIL_INPUT)
        ).is_displayed()

    def is_login_successful(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.PROFILE_ICON)
        ).is_displayed()

    def get_current_url(self):
        return self.driver.current_url

    # Verify whether an error message is displayed
    def is_error_message_displayed(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.ERROR_MESSAGE)
        ).is_displayed()

    # Retrieve the login error message
    def get_error_message(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.ERROR_MESSAGE)
        ).text

    # Verify that the user remains on the login page
    def is_user_on_login_page(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.EMAIL_INPUT)
        ).is_displayed()

    # Verify whether an error message is displayed
    def is_error_message_displayed(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.ERROR_MESSAGE)
        ).is_displayed()

    # Retrieve the login error message
    def get_error_message(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.ERROR_MESSAGE)
        ).text

    # Verify that the user remains on the login page
    def is_user_on_login_page(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.EMAIL_INPUT)
        ).is_displayed()

    # Open the user profile menu
    def click_profile_icon(self):
        self.wait.until(
            EC.element_to_be_clickable(self.PROFILE_ICON)
        ).click()

    # Click the Logout option
    def click_logout(self):
        self.wait.until(
            EC.element_to_be_clickable(self.LOGOUT_BUTTON)
        ).click()

    # Verify profile icon disappears after logout
    def is_user_logged_out(self):
        return self.wait.until(
            EC.invisibility_of_element_located(
                self.PROFILE_ICON
            )
        )