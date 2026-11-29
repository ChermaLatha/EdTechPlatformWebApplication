from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from urllib.parse import urlparse


class HomePage:

    URL = "https://www.guvi.in"

    # Locators
    BODY = (By.TAG_NAME, "body")

    LOGIN_BUTTON = (By.XPATH, "//button[@id='login-btn']")


    SIGNUP_BUTTON = (By.XPATH, "//button[normalize-space()='Sign up']")


    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def launch_application(self):
        self.driver.get(self.URL)

    def wait_for_page_load(self):
        self.wait.until(
            lambda driver: driver.execute_script(
                "return document.readyState"
            ) == "complete"
        )

    def is_page_loaded(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.BODY)
        ).is_displayed()

    def get_current_url(self):
        return self.driver.current_url

    def get_page_title(self):
        return self.driver.title

    def is_login_button_visible(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.LOGIN_BUTTON)
        ).is_displayed()

    def is_login_button_clickable(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.LOGIN_BUTTON)
        ).is_enabled()

    def click_login_button(self):
        self.wait.until(
            EC.element_to_be_clickable(self.LOGIN_BUTTON)
        ).click()

    def is_signup_button_visible(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.SIGNUP_BUTTON)
        ).is_displayed()

    def is_signup_button_clickable(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.SIGNUP_BUTTON)
        ).is_enabled()

    def click_signup_button(self):
        signup_button = self.wait.until(
            EC.element_to_be_clickable(self.SIGNUP_BUTTON))


        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});",signup_button)
        signup_button.click()

    def get_base_url(self):
        parsed_url = urlparse(self.driver.current_url)

        return f"{parsed_url.scheme}://{parsed_url.netloc}{parsed_url.path}"

    def wait_for_url(self, expected_url):

        try:
            self.wait.until(
                lambda driver: self.get_base_url() == expected_url
            )

        except TimeoutException:
            print("Expected URL:", expected_url)
            print("Actual URL:", self.driver.current_url)
            print("Actual base URL:", self.get_base_url())
            raise

    # Navigation menu locators
    COURSES_MENU = (
        By.XPATH, "//header//*[normalize-space()='Courses']"
    )

    LIVE_CLASSES_MENU = (
        By.XPATH, "//header//*[normalize-space()='LIVE Classes']"
    )

    PRACTICE_MENU = (
        By.XPATH, "//header//*[normalize-space()='Practice']"
    )

    # Verify Courses menu visibility
    def is_courses_menu_visible(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.COURSES_MENU)
        ).is_displayed()

    # Verify LIVE Classes menu visibility
    def is_live_classes_menu_visible(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.LIVE_CLASSES_MENU)
        ).is_displayed()

    # Verify Practice menu visibility
    def is_practice_menu_visible(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.PRACTICE_MENU)
        ).is_displayed()

    # Verify whether a navigation menu is clickable
    def is_menu_clickable(self, locator):
        return self.wait.until(
            EC.element_to_be_clickable(locator)
        ).is_enabled()

    # Dobby Assistant locator
    DOBBY_ASSISTANT = (
        By.XPATH,"//span[@id='zs_fl_chat']")

    # Verify Dobby Assistant visibility
    def is_dobby_assistant_visible(self):
        return WebDriverWait(self.driver, 30).until(
            EC.visibility_of_element_located(
                self.DOBBY_ASSISTANT
            )
        ).is_displayed()