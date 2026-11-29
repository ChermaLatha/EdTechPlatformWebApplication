import os
import pytest
import logging
from Pages.home_page import HomePage
from Pages.login_page import LoginPage

logger = logging.getLogger(__name__)


# TC06 - Verify login with valid credentials
def test_login_with_valid_credentials(driver):

    home_page = HomePage(driver)
    login_page = LoginPage(driver)

    email = os.getenv("GUVI_EMAIL")
    password = os.getenv("GUVI_PASSWORD")

    if not email or not password:
        pytest.fail("GUVI login credentials are not configured")

    try:
        home_page.launch_application()
        home_page.wait_for_page_load()

        logger.info("GUVI application launched successfully")

        home_page.click_login_button()
        home_page.wait_for_url(LoginPage.URL)

        logger.info("Navigated to login page")

        assert login_page.is_login_page_loaded(), \
            "Login page failed to load"

        login_page.enter_email(email)

        logger.info("Email entered successfully")

        login_page.enter_password(password)

        logger.info("Password entered successfully")

        login_page.click_login()

        logger.info("Login button clicked successfully")

        # Validate successful login using profile icon
        assert login_page.is_login_successful(), \
            "User login failed: Profile icon is not visible"

        logger.info("User profile icon is visible")

        logger.info(f"Redirected URL: {driver.current_url}")

        logger.info("TC06 PASSED: User logged in successfully")

    except Exception:
        logger.error(f"Current URL: {driver.current_url}")

        os.makedirs("Reports", exist_ok=True)

        driver.save_screenshot("Reports/TC06_failed.png")

        logger.exception("TC06 FAILED")
        raise


# TC07 - Verify login with invalid credentials
def test_login_with_invalid_credentials(driver):

        home_page = HomePage(driver)
        login_page = LoginPage(driver)

        invalid_email = "invaliduser@example.com"
        invalid_password = "InvalidPassword123"

        try:
            home_page.launch_application()
            home_page.wait_for_page_load()

            logger.info("GUVI application launched successfully")

            home_page.click_login_button()
            home_page.wait_for_url(LoginPage.URL)

            logger.info("Navigated to login page")

            login_page.enter_email(invalid_email)

            logger.info("Invalid email entered")

            login_page.enter_password(invalid_password)

            logger.info("Invalid password entered")

            login_page.click_login()

            logger.info("Login button clicked successfully")

            # Validate error message
            assert login_page.is_error_message_displayed(), \
                "Error message is not displayed"

            error_message = login_page.get_error_message()

            logger.info(f"Error message: {error_message}")

            assert error_message.strip(), \
                "Error message is empty"

            # Validate unsuccessful login
            assert login_page.is_user_on_login_page(), \
                "User unexpectedly navigated away from login page"

            logger.info("User remains on login page")

            logger.info("TC07 PASSED: Invalid login rejected")

        except Exception:
            os.makedirs("Reports", exist_ok=True)
            driver.save_screenshot("Reports/TC07_failed.png")

            logger.exception("TC07 FAILED")
            raise

# TC10 - Verify logout functionality
def test_verify_logout(driver):

    home_page = HomePage(driver)
    login_page = LoginPage(driver)

    email = os.getenv("GUVI_EMAIL")
    password = os.getenv("GUVI_PASSWORD")

    if not email or not password:
        pytest.fail("GUVI login credentials are not configured")

    try:
        home_page.launch_application()
        home_page.wait_for_page_load()

        logger.info("GUVI application launched successfully")

        home_page.click_login_button()
        home_page.wait_for_url(LoginPage.URL)

        logger.info("Navigated to login page")

        login_page.enter_email(email)
        login_page.enter_password(password)

        logger.info("Valid credentials entered")

        login_page.click_login()

        logger.info("Login button clicked successfully")

        # Verify successful login
        assert login_page.is_login_successful(), \
            "User login failed"

        logger.info("User logged in successfully")

        # Open profile menu
        login_page.click_profile_icon()

        logger.info("Profile menu opened successfully")

        # Perform logout
        login_page.click_logout()

        logger.info("Logout button clicked successfully")

        # Verify profile icon disappears
        assert login_page.is_user_logged_out(), \
            "Profile icon is still visible after logout"

        logger.info("Profile icon is no longer visible")

        # Validate redirection to homepage or login page
        actual_url = home_page.get_base_url()

        assert actual_url in (
            "https://www.guvi.in/",
            LoginPage.URL
        ), f"Unexpected logout redirection: {actual_url}"

        logger.info(f"Redirected URL: {driver.current_url}")

        # Validate unauthenticated page
        if actual_url == "https://www.guvi.in/":

            assert home_page.is_login_button_visible(), \
                "Login button is not visible after logout"

            assert home_page.is_signup_button_visible(), \
                "Sign-Up button is not visible after logout"

            logger.info("Login and Sign-Up buttons are visible")

        else:
            assert login_page.is_login_page_loaded(), \
                "Login page failed to load after logout"

            logger.info("Login page displayed successfully")

        logger.info("TC10 PASSED: User logged out successfully")

    except Exception:
        os.makedirs("Reports", exist_ok=True)
        driver.save_screenshot("Reports/TC10_failed.png")

        logger.exception("TC10 FAILED")
        raise