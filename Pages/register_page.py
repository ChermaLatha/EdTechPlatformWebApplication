from urllib.parse import urlparse
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class RegisterPage:

    URL = "https://www.guvi.in/register/"

    EMAIL_INPUT = (By.ID, "email")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def wait_for_registration_page(self):
        self.wait.until(
            lambda driver: self.get_base_url() == self.URL
        )

    def is_registration_page_loaded(self):
        self.wait.until(
            lambda driver: driver.execute_script(
                "return document.readyState"
            ) == "complete"
        )

        return self.wait.until(
            EC.visibility_of_element_located(self.EMAIL_INPUT)
        ).is_displayed()

    def get_current_url(self):
        return self.driver.current_url

    def get_base_url(self):
        parsed_url = urlparse(self.driver.current_url)

        return f"{parsed_url.scheme}://{parsed_url.netloc}{parsed_url.path}"