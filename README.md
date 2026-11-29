# Automation Testing of GUVI EdTech Web Application

## Project Overview

This project automates the functional testing of the GUVI EdTech web application using Selenium WebDriver, Python and Pytest. The framework follows the Page Object Model (POM) design pattern to improve code reusability, readability and maintainability.

**Application URL:** https://www.guvi.in

## Project Objective

The objective of this project is to validate the major functionalities of the GUVI web application, including homepage loading, page title, navigation, registration, positive and negative login scenarios, chatbot visibility and logout functionality.

## Technologies Used

- Python
- Selenium WebDriver
- Pytest
- Pytest HTML
- Page Object Model
- Python Logging
- Git and GitHub
- PyCharm IDE

## Framework Architecture

The project follows the Page Object Model design pattern.

| Component | Description |
|---|---|
| Pages | Contains page locators and reusable methods |
| Testcases | Contains test scenarios and assertions |
| conftest.py | Handles browser initialization and teardown |
| pytest.ini | Contains Pytest and logging configurations |
| Reports | Stores HTML reports and failure screenshots |
| Logs | Stores test execution logs |
| requirements.txt | Contains required Python packages |

## Test Scenarios

| Test Case ID | Description |
|---|---|
| TC01 | Verify whether the GUVI URL is valid |
| TC02 | Verify the webpage title |
| TC03 | Verify Login button visibility and clickability |
| TC04 | Verify Sign-Up button visibility and clickability |
| TC05 | Verify registration page navigation and loading |
| TC06 | Verify login with valid credentials |
| TC07 | Verify login with invalid credentials |
| TC08 | Verify Courses, LIVE Classes and Practice menu items |
| TC09 | Verify Dobby GUVI Assistant visibility |
| TC10 | Verify logout functionality |

## Framework Features

- Object-oriented programming principles
- Page Object Model architecture
- Reusable page methods
- Cross-browser testing
- Positive and negative test scenarios
- Explicit waits
- Exception handling
- Test execution logging
- Failure screenshot capture
- HTML report generation
- Independent test execution
- Automatic browser cleanup
- Credential management using environment variables

## Installation

Clone the GitHub repository and open the project in PyCharm.

Install the required dependencies:

`pip install -r requirements.txt`

## Credential Configuration

Configure valid GUVI account credentials using PowerShell environment variables:

`$env:GUVI_EMAIL = 'your_registered_email'`

`$env:GUVI_PASSWORD = 'your_valid_password'`

Actual credentials must not be committed to GitHub.

## Test Execution

Run all test cases:

`python -m pytest -v -s`

Run homepage test cases:

`python -m pytest Testcases/test_home_page.py -v -s`

Run login and logout test cases:

`python -m pytest Testcases/test_login_page.py -v -s`

## Cross-Browser Testing

Chrome:

`python -m pytest --browser=chrome -v -s`

Firefox:

`python -m pytest --browser=firefox -v -s`

Edge:

`python -m pytest --browser=edge -v -s`

Safari:

`python -m pytest --browser=safari -v -s`

Safari execution requires macOS and Safari WebDriver configuration.

## HTML Report Generation

Execute the following command:

`python -m pytest -v -s --html=Reports/report.html --self-contained-html`

The generated report is available in the Reports directory.

## Logging and Exception Handling

Python logging is used to record test execution steps, validation results and failure details. Exceptions are logged and raised to ensure failed test cases are reported correctly.

Failure screenshots are captured for the implemented screenshot-enabled test cases.

The browser is closed using Pytest fixture teardown after each test case.

## Observations

- The current GUVI webpage title differs from the title specified in the original assignment.
- Registration navigation includes a dynamic sourceUri query parameter. The base URL is validated separately.
- Successful login displays the authenticated profile icon on the GUVI homepage instead of necessarily redirecting to a dedicated dashboard.
- Website changes may require updates to element locators and expected results.

## Conclusion

This automation framework provides a structured and maintainable approach to validating the major functional scenarios of the GUVI EdTech web application using Selenium, Python and Pytest.