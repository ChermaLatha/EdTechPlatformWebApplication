import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Select chrome, firefox, edge or safari"
    )


@pytest.fixture
def driver(request):

    browser = request.config.getoption("--browser").lower()

    if browser == "chrome":
        options = webdriver.ChromeOptions()
        options.add_argument("--incognito")
        driver = webdriver.Chrome(options=options)

    elif browser == "firefox":
        options = webdriver.FirefoxOptions()
        options.add_argument("-private")
        driver = webdriver.Firefox(options=options)

    elif browser == "edge":
        options = webdriver.EdgeOptions()
        options.add_argument("--inprivate")
        driver = webdriver.Edge(options=options)

    elif browser == "safari":
        driver = webdriver.Safari()

    else:
        raise ValueError(f"Unsupported browser: {browser}")

    driver.maximize_window()
    driver.set_page_load_timeout(60)

    yield driver

    driver.quit()