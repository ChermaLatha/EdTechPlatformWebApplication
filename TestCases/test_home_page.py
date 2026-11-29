import logging
import os
from urllib.parse import urlparse
from Pages.home_page import HomePage
from Pages.login_page import LoginPage
from Pages.register_page import RegisterPage

logger = logging.getLogger(__name__)


# TC01 - Verify whether the GUVI URL is valid
def test_verify_valid_url(driver):

    logger.info("TC01: Verify whether the GUVI URL is valid")

    home_page = HomePage(driver)

    try:
        home_page.launch_application()
        home_page.wait_for_page_load()

        logger.info("GUVI application launched")

        actual_url = home_page.get_current_url()

        logger.info(f"Actual URL: {actual_url}")

        parsed_url = urlparse(actual_url)

        assert parsed_url.hostname in ( "www.guvi.in", "guvi.in"), "Invalid application URL"

        assert parsed_url.scheme == "https", \
            "Application is not using HTTPS"

        assert home_page.is_page_loaded(), \
            "Web application failed to load"

        logger.info("TC01 PASSED: Application loaded successfully")

    except Exception:
        logger.exception("TC01 FAILED")
        raise


# TC02 - Verify the webpage title
def test_verify_page_title(driver):

    logger.info("TC02: Verify the webpage title")

    home_page = HomePage(driver)

    try:
        home_page.launch_application()
        home_page.wait_for_page_load()

        expected_title = "GUVI | Learn to code in your native language"

        actual_title = home_page.get_page_title()

        logger.info(f"Expected title: {expected_title}")
        logger.info(f"Actual title: {actual_title}")

        assert actual_title == expected_title, (
            f"Title mismatch. Expected: '{expected_title}', "
            f"Actual: '{actual_title}'"
        )

        logger.info("TC02 PASSED: Page title verified successfully")

    except Exception:
        logger.exception("TC02 FAILED")
        raise



# TC03 - Verify Login button visibility and clickability
def test_verify_login_button(driver):

    home_page = HomePage(driver)
    login_page = LoginPage(driver)

    try:
        home_page.launch_application()
        home_page.wait_for_page_load()

        logger.info("GUVI application launched successfully")

        assert home_page.is_login_button_visible(), \
            "Login button is not visible"

        logger.info("Login button is visible")

        assert home_page.is_login_button_clickable(), \
            "Login button is not clickable"

        logger.info("Login button is clickable")

        home_page.click_login_button()

        logger.info("Login button clicked successfully")

        home_page.wait_for_url(LoginPage.URL)

        expected_url = LoginPage.URL
        actual_url = home_page.get_base_url()

        logger.info(f"Full URL: {driver.current_url}")
        logger.info(f"Expected URL: {expected_url}")
        logger.info(f"Actual base URL: {actual_url}")

        assert actual_url == expected_url, \
            "Login page URL mismatch"

        logger.info("Login page URL verified successfully")

        assert login_page.is_login_page_loaded(), \
            "Login page failed to load"

        logger.info("Login page loaded successfully")

        logger.info("TC03 PASSED: Login page verified")

    except Exception:
        logger.error(f"Current URL: {driver.current_url}")
        logger.exception("TC03 FAILED")
        raise

# TC04 - Verify Sign-Up button visibility and clickability
def test_verify_signup_button(driver):

    home_page = HomePage(driver)
    register_page = RegisterPage(driver)

    try:
        home_page.launch_application()
        home_page.wait_for_page_load()

        logger.info("GUVI application launched successfully")

        assert home_page.is_signup_button_visible(), \
            "Sign-Up button is not visible"

        logger.info("Sign-Up button is visible")

        assert home_page.is_signup_button_clickable(), \
            "Sign-Up button is not clickable"

        logger.info("Sign-Up button is clickable")

        home_page.click_signup_button()

        logger.info("Sign-Up button clicked successfully")

        register_page.wait_for_registration_page()

        expected_url = "https://www.guvi.in/register/"
        actual_url = register_page.get_base_url()

        logger.info(f"Full URL: {register_page.get_current_url()}")
        logger.info(f"Expected URL: {expected_url}")
        logger.info(f"Actual base URL: {actual_url}")

        assert actual_url == expected_url, \
            f"URL mismatch: {actual_url}"

        logger.info("TC04 PASSED: Sign-Up button verified")

    except Exception:
        logger.exception("TC04 FAILED")
        raise

# TC05 - Verify navigation to registration page
def test_verify_registration_page(driver):

    home_page = HomePage(driver)
    register_page = RegisterPage(driver)

    try:
        home_page.launch_application()
        home_page.wait_for_page_load()

        logger.info("GUVI application launched successfully")

        home_page.click_signup_button()

        logger.info("Sign-Up button clicked successfully")

        register_page.wait_for_registration_page()

        expected_url = "https://www.guvi.in/register/"
        actual_url = register_page.get_base_url()

        logger.info(f"Full URL: {register_page.get_current_url()}")
        logger.info(f"Expected URL: {expected_url}")
        logger.info(f"Actual base URL: {actual_url}")

        assert actual_url == expected_url, \
            "Registration page URL mismatch"

        logger.info("Registration page URL verified")

        assert register_page.is_registration_page_loaded(), \
            "Registration page failed to load"

        logger.info("Registration page loaded successfully")

        logger.info("TC05 PASSED: Registration page verified")

    except Exception:
        logger.exception("TC05 FAILED")
        raise

# TC08 - Verify navigation menu items
def test_verify_navigation_menu(driver):

    home_page = HomePage(driver)

    try:
        home_page.launch_application()
        home_page.wait_for_page_load()

        logger.info("GUVI application launched successfully")

        # Validate Courses menu
        assert home_page.is_courses_menu_visible(), \
            "Courses menu is not visible"

        assert home_page.is_menu_clickable(
            home_page.COURSES_MENU
        ), "Courses menu is not clickable"

        logger.info("Courses menu is visible and enabled")

        # Validate LIVE Classes menu
        assert home_page.is_live_classes_menu_visible(), \
            "LIVE Classes menu is not visible"

        assert home_page.is_menu_clickable(
            home_page.LIVE_CLASSES_MENU
        ), "LIVE Classes menu is not clickable"

        logger.info("LIVE Classes menu is visible and enabled")

        # Validate Practice menu
        assert home_page.is_practice_menu_visible(), \
            "Practice menu is not visible"

        assert home_page.is_menu_clickable(
            home_page.PRACTICE_MENU
        ), "Practice menu is not clickable"

        logger.info("Practice menu is visible and enabled")

        logger.info("TC08 PASSED: Navigation menus verified")

    except Exception:
        os.makedirs("Reports", exist_ok=True)
        driver.save_screenshot("Reports/TC08_failed.png")

        logger.exception("TC08 FAILED")
        raise

# TC09 - Verify Dobby GUVI Assistant
def test_verify_dobby_assistant(driver):

    home_page = HomePage(driver)

    try:
        home_page.launch_application()
        home_page.wait_for_page_load()

        logger.info("GUVI application launched successfully")

        # Validate chatbot visibility
        assert home_page.is_dobby_assistant_visible(), \
            "Dobby GUVI Assistant is not visible"

        logger.info("Dobby GUVI Assistant is visible")

        logger.info("TC09 PASSED: Dobby Assistant verified")

    except Exception:
        os.makedirs("Reports", exist_ok=True)
        driver.save_screenshot("Reports/TC09_failed.png")

        logger.exception("TC09 FAILED")
        raise