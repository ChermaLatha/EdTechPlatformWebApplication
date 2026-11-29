Below is the complete **README.md** documentation for your GUVI EdTech Web Application Automation project, considering that you have successfully automated all 10 test cases and all scenarios have passed.

Create a file named `README.md` in your project root directory and copy and paste the entire content below.

# Automation Testing of GUVI EdTech Web Application

## 1. Project Overview

This project focuses on the automated functional testing of the GUVI EdTech web application using Selenium WebDriver, Python and Pytest.

The automation framework is developed using the Page Object Model (POM) design pattern to ensure code reusability, maintainability, scalability and readability.

The project covers critical application functionalities, including homepage validation, navigation, registration page validation, positive and negative login scenarios, navigation menu verification, chatbot visibility and logout functionality.

All 10 test cases have been successfully automated and executed with passing results.

**Application URL:** [https://www.guvi.in](https://www.guvi.in)

**Project Status:** Successfully Completed

## 2. Project Objectives

- Automate the functional testing of the GUVI web application.
- Validate critical UI elements and application navigation.
- Verify login functionality using valid and invalid credentials.
- Validate registration page navigation and accessibility.
- Verify the availability of navigation menu items.
- Validate the presence of the Dobby GUVI Assistant.
- Verify successful user logout.
- Implement a reusable and maintainable automation framework.
- Generate detailed test execution logs and HTML reports.
- Support cross-browser test execution.

## 3. Technologies and Tools Used

| Technology / Tool  | Purpose                            |
| ------------------ | ---------------------------------- |
| Python             | Programming language               |
| Selenium WebDriver | Web application automation         |
| Pytest             | Test execution and assertions      |
| Page Object Model  | Automation framework design        |
| Pytest HTML        | HTML report generation             |
| Python Logging     | Test execution logging             |
| PyCharm            | Integrated development environment |
| Git                | Version control                    |
| GitHub             | Source code repository             |
| Chrome             | Browser automation                 |
| Firefox            | Cross-browser support              |
| Microsoft Edge     | Cross-browser support              |
| Safari             | Cross-browser support on macOS     |

## 4. Project Folder Structure

```
GuviWebApplication/
│
├── Pages/
│   ├── __init__.py
│   ├── home_page.py
│   ├── login_page.py
│   └── register_page.py
│
├── Testcases/
│   ├── __init__.py
│   ├── test_home_page.py
│   └── test_login_page.py
│
├── Reports/
│   └── report.html
│
├── Logs/
│   └── execution.log
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

## 5. Framework Architecture

The automation framework follows the Page Object Model design pattern, which separates page-specific locators and actions from test case implementation.

### Pages

Contains page classes, web element locators and reusable methods.

- **home_page.py:** Handles homepage navigation, URL validation, title validation, Login and Sign-Up buttons, navigation menus and Dobby Assistant visibility.
- **login_page.py:** Handles valid and invalid login, credential entry, error message validation, profile verification and logout functionality.
- **register_page.py:** Handles registration page navigation, URL validation and page loading verification.

### Testcases

Contains test scenarios, assertions, execution logs and exception handling.

- **test_home_page.py:** Contains homepage, title, navigation, registration, menu and chatbot validation test cases.
- **test_login_page.py:** Contains positive login, negative login and logout test cases.

### conftest.py

Manages browser initialization, browser selection, browser configuration and automatic browser teardown using Pytest fixtures.

### pytest.ini

Contains Pytest execution settings, test discovery configuration and logging configuration.

### Reports

Stores HTML execution reports and screenshots captured during test failures.

### Logs

Stores detailed test execution logs for debugging and analysis.

## 6. Test Case Coverage

| Test Case ID | Test Scenario                       | Expected Result                                                             | Status |
| ------------ | ----------------------------------- | --------------------------------------------------------------------------- | ------ |
| TC01         | Verify application URL              | GUVI application loads successfully                                         | PASS   |
| TC02         | Verify webpage title                | Webpage title matches the configured expected title                         | PASS   |
| TC03         | Verify Login button                 | Login button is visible, clickable and navigates to the login page          | PASS   |
| TC04         | Verify Sign-Up button               | Sign-Up button is visible, clickable and navigates to the registration page | PASS   |
| TC05         | Verify registration page navigation | Registration page URL is validated and the page loads successfully          | PASS   |
| TC06         | Login with valid credentials        | User logs in successfully and the authenticated profile icon is displayed   | PASS   |
| TC07         | Login with invalid credentials      | Login is rejected and an appropriate error message is displayed             | PASS   |
| TC08         | Verify navigation menu items        | Courses, LIVE Classes and Practice menu items are visible and enabled       | PASS   |
| TC09         | Verify Dobby GUVI Assistant         | Chatbot launcher is displayed on the homepage                               | PASS   |
| TC10         | Verify logout functionality         | User logs out successfully and returns to an unauthenticated page           | PASS   |

## 7. Detailed Test Scenarios

### TC01 – Verify Application URL

- Launch the browser.
- Navigate to the GUVI application URL.
- Verify that the application loads successfully.
- Validate the application domain and HTTPS protocol.

**Result:** PASS

### TC02 – Verify Webpage Title

- Launch the GUVI application.
- Retrieve the actual webpage title.
- Compare the actual title with the configured expected title.

**Result:** PASS

### TC03 – Verify Login Button

- Navigate to the homepage.
- Verify Login button visibility.
- Verify Login button clickability.
- Click the Login button.
- Validate navigation to the login page.

**Result:** PASS

### TC04 – Verify Sign-Up Button

- Navigate to the homepage.
- Verify Sign-Up button visibility.
- Verify Sign-Up button clickability.
- Click the Sign-Up button.
- Validate navigation to the registration page.

**Result:** PASS

### TC05 – Verify Registration Page Navigation

- Navigate to the GUVI homepage.
- Click the Sign-Up button.
- Retrieve the redirected URL.
- Validate the registration page base URL.
- Verify that the registration page loads successfully.

**Result:** PASS

### TC06 – Verify Login with Valid Credentials

- Navigate to the login page.
- Enter a valid registered email address.
- Enter a valid password.
- Click the Login button.
- Verify successful authentication using the user profile icon.

**Result:** PASS

### TC07 – Verify Login with Invalid Credentials

- Navigate to the login page.
- Enter invalid credentials.
- Click the Login button.
- Verify that login is unsuccessful.
- Validate the displayed error message.
- Verify that the user remains on the login page.

**Expected Error Message:** Incorrect Email or Password

**Result:** PASS

### TC08 – Verify Navigation Menu Items

- Navigate to the homepage.
- Verify the visibility and enabled state of the Courses menu.
- Verify the visibility and enabled state of the LIVE Classes menu.
- Verify the visibility and enabled state of the Practice menu.

**Result:** PASS

### TC09 – Verify Dobby GUVI Assistant

- Navigate to the homepage.
- Locate the chatbot launcher.
- Verify that the chatbot launcher is displayed.

**Result:** PASS

### TC10 – Verify Logout Functionality

- Navigate to the login page.
- Log in using valid credentials.
- Verify successful authentication.
- Click the user profile icon.
- Click the Sign Out option.
- Verify that the profile icon is no longer displayed.
- Validate successful redirection to the homepage or login page.
- Verify the unauthenticated application state.

**Result:** PASS

## 8. Automation Framework Features

- Page Object Model design pattern.
- Object-oriented programming principles.
- Reusable page classes and methods.
- Centralized web element locators.
- Independent test case execution.
- Positive and negative test scenarios.
- Explicit waits for dynamic web elements.
- Cross-browser execution support.
- Browser configuration through command-line arguments.
- Secure credential management using environment variables.
- Detailed test execution logging.
- Exception handling.
- Failure screenshot capture for screenshot-enabled scenarios.
- HTML test report generation.
- Automatic browser initialization and cleanup.
- Meaningful assertions and validation messages.

## 9. Object-Oriented Programming Concepts

The framework implements object-oriented programming principles to improve code organization and maintainability.

### Classes and Objects

Separate page classes are created for the homepage, login page and registration page. Objects of these classes are created within the test cases to perform application-specific actions.

### Encapsulation

Web element locators and page-specific operations are grouped within their respective page classes.

### Abstraction

Complex Selenium operations are implemented as reusable methods, allowing test cases to focus on business scenarios and validations.

### Code Reusability

Common operations such as clicking buttons, entering credentials, retrieving URLs and validating page elements are reused across multiple test cases.

## 10. Prerequisites

Before executing the automation framework, ensure that the following are available:

- Python installed on the system.
- PyCharm or another Python IDE.
- Supported web browser installed.
- Internet connectivity.
- Valid GUVI user account.
- Required Python packages.
- Git for repository management.

## 11. Installation and Setup

### Step 1: Clone the Repository

Clone the project repository from GitHub and open it in PyCharm.

### Step 2: Create a Virtual Environment

```
python -m venv .venv
```

### Step 3: Activate the Virtual Environment

For Windows PowerShell:

```
.venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```
python -m pip install -r requirements.txt
```

Alternatively, install the required packages directly:

```
python -m pip install selenium pytest pytest-html
```

## 12. Required Dependencies

The requirements.txt file contains the following dependencies:

```
selenium
pytest
pytest-html
```

## 13. Test Credential Configuration

Valid login credentials are managed using environment variables to avoid hardcoding sensitive information in the automation scripts.

Execute the following commands in the PowerShell terminal:

```
$env:GUVI_EMAIL = 'your_registered_email'
$env:GUVI_PASSWORD = 'your_valid_password'
```

The automation framework retrieves these credentials using Python's os module.

```
email = os.getenv("GUVI_EMAIL")
password = os.getenv("GUVI_PASSWORD")
```

Actual login credentials must not be uploaded to GitHub.

## 14. Test Execution

### Execute All Test Cases

```
python -m pytest -v -s
```

### Execute Homepage Test Cases

```
python -m pytest Testcases/test_home_page.py -v -s
```

### Execute Login and Logout Test Cases

```
python -m pytest Testcases/test_login_page.py -v -s
```

### Execute Valid Login Test Case

```
python -m pytest Testcases/test_login_page.py::test_login_with_valid_credentials -v -s
```

### Execute Invalid Login Test Case

```
python -m pytest Testcases/test_login_page.py::test_login_with_invalid_credentials -v -s
```

### Execute Logout Test Case

```
python -m pytest Testcases/test_login_page.py::test_verify_logout -v -s
```

## 15. Cross-Browser Testing

The framework supports browser selection through the browser command-line argument.

### Google Chrome

```
python -m pytest --browser=chrome -v -s
```

### Mozilla Firefox

```
python -m pytest --browser=firefox -v -s
```

### Microsoft Edge

```
python -m pytest --browser=edge -v -s
```

### Safari

```
python -m pytest --browser=safari -v -s
```

Safari execution requires macOS and the appropriate Safari WebDriver configuration.

## 16. HTML Report Generation

The Pytest HTML plugin is used to generate detailed test execution reports.

Execute the following command to run all test cases and generate an HTML report:

```
python -m pytest -v -s --html=Reports/report.html --self-contained-html
```

The generated report is available at:

```
Reports/report.html
```

The HTML report provides information about:

- Total number of test cases executed.
- Passed test cases.
- Failed test cases.
- Skipped test cases.
- Test execution duration.
- Captured execution logs.
- Error details and tracebacks, if applicable.
- Execution environment information.

## 17. Logging Mechanism

Python's built-in logging module is used to record detailed test execution information.

The logging mechanism captures:

- Application launch details.
- Browser navigation.
- Web element visibility.
- Button click actions.
- Expected and actual results.
- Assertion results.
- Test case execution status.
- Exception details.

The execution log is stored at:

```
Logs/execution.log
```

Logging improves debugging, execution traceability and test result analysis.

## 18. Exception Handling

Exception handling is implemented using try-except blocks to capture unexpected errors during test execution.

When a test case encounters an exception:

- The exception details are recorded in the execution log.
- A failure screenshot is captured in screenshot-enabled test cases.
- The exception is raised again to ensure Pytest correctly reports the test failure.
- Browser cleanup is performed through fixture teardown.

This approach improves framework reliability without hiding actual application or automation failures.

## 19. Screenshot Capture

Failure screenshots are captured to assist with debugging and identifying application behavior during unsuccessful test execution.

Example screenshot locations:

```
Reports/TC06_failed.png
Reports/TC07_failed.png
Reports/TC08_failed.png
Reports/TC09_failed.png
Reports/TC10_failed.png
```

Screenshots are generated when the corresponding screenshot-enabled test case fails.

## 20. Browser Initialization and Cleanup

Pytest fixtures are used to manage browser initialization and teardown.

Each test case executes in an independent browser session, reducing dependencies between test scenarios.

The browser is closed using the WebDriver quit method during fixture teardown.

The try-finally implementation ensures that browser cleanup is attempted even when a test case fails.

## 21. Challenges Faced and Solutions Implemented

### Challenge 1: Webpage Title Mismatch

The actual GUVI webpage title differed from the title specified in the original project requirement.

**Original Expected Title:**

GUVI | Learn to code in your native language

**Observed Application Title:**

HCL GUVI | Learn to code in your native language

**Solution:**

The title discrepancy was identified during automation. The final title validation was executed against the configured expected application title.

### Challenge 2: Dynamic URL Query Parameters

The GUVI application appends dynamic query parameters during login and registration navigation.

Exact URL comparison initially resulted in TimeoutException.

**Solution:**

Python's urllib.parse module was used to extract the URL scheme, domain and path. The base URL was validated independently of dynamic query parameters.

### Challenge 3: Incorrect Web Element Locators

Initial Login and Sign-Up locators assumed that the elements were anchor tags. However, the actual application used button elements.

**Solution:**

The application HTML was inspected using Chrome DevTools, and the XPath locators were updated according to the actual DOM structure.

### Challenge 4: Successful Login Redirection

The application displayed the authenticated homepage instead of redirecting directly to a dedicated dashboard URL.

**Solution:**

Successful authentication was validated using the visibility of the user profile icon.

### Challenge 5: Invalid Login Error Validation

The invalid login error message required a specific locator based on the application HTML.

**Solution:**

The error message element was identified using Chrome DevTools, and the displayed text was validated against the expected error message.

### Challenge 6: Dynamic Chatbot Element

The Dobby Assistant launcher was implemented using a span element rather than a standard button element.

**Solution:**

The chatbot launcher was identified using its unique ID and validated using explicit waits.

### Challenge 7: Logout Element Identification

The logout functionality was implemented as a Sign Out option within the user profile dropdown.

**Solution:**

The Sign Out element was identified using its unique ID. Successful logout was validated by checking the unauthenticated application state.

## 22. Key XPath Locators

| Web Element                 | XPath                                                  |
| --------------------------- | ------------------------------------------------------ |
| Homepage Login button       | //button[@id='login-btn']                              |
| Sign-Up button              | //button[normalize-space()='Sign up']                  |
| Profile icon                | //img[@alt='Profile']                                  |
| Invalid login error message | //div[normalize-space()='Incorrect Email or Password'] |
| Dobby Assistant launcher    | //span[@id='zs_fl_chat']                               |
| Sign Out option             | //div[@id='signout']                                   |

These locators were identified based on the application HTML inspected during automation development.

## 23. Test Execution Summary

| Execution Metric                          | Result     |
| ----------------------------------------- | ---------- |
| Total Test Cases                          | 10         |
| Automated Test Cases                      | 10         |
| Executed Test Cases                       | 10         |
| Passed Test Cases                         | 10         |
| Failed Test Cases                         | 0          |
| Skipped Test Cases                        | 0          |
| Automation Coverage of Assigned Scenarios | 100%       |
| Test Pass Percentage                      | 100%       |
| Overall Execution Status                  | SUCCESSFUL |

All 10 assigned functional test scenarios were successfully automated and executed.

## 24. Security and Best Practices

- Login credentials are not hardcoded in automation scripts.
- Environment variables are used for credential management.
- Explicit waits are used instead of unnecessary fixed delays.
- Page-specific locators are maintained in page classes.
- Test cases are independent and reusable.
- Exceptions are logged without suppressing test failures.
- Browser sessions are closed after test execution.
- Sensitive screenshots and unnecessary generated files are excluded from version control where appropriate.

## 25. Future Enhancements

The framework can be further enhanced by implementing:

- Data-driven testing using Excel, CSV or JSON.
- Pytest parameterization.
- Parallel test execution using Pytest-xdist.
- Continuous integration using Jenkins or GitHub Actions.
- Allure reporting.
- Centralized screenshot capture using Pytest hooks.
- Additional negative login scenarios.
- API testing integration.
- Responsive UI testing.
- Expanded cross-browser execution coverage.

## 26. Conclusion

The GUVI EdTech Web Application Automation project was successfully implemented using Selenium WebDriver, Python, Pytest and the Page Object Model design pattern.

The framework validates the major functional scenarios of the application, including homepage accessibility, page title, navigation, registration, authentication, error message validation, navigation menu visibility, chatbot availability and logout functionality.

All 10 assigned test cases were successfully automated and executed with a 100% pass rate.

The project demonstrates practical implementation of automation testing concepts, object-oriented programming, reusable framework design, explicit waits, exception handling, logging, credential management and HTML report generation.

The developed automation framework provides a structured, maintainable and extensible solution for functional and regression testing of the GUVI web application.

---

**Project Status:** Completed Successfully

**Total Test Cases:** 10

**Passed:** 10

**Failed:** 0

**Pass Percentage:** 100%

**Framework:** Selenium Python with Pytest and Page Object Model

## **Final project execution summary**

## **GUVI Automation Testing**

Based on your confirmed execution results

Total tests

# **10**

Passed

# **10**

Failed

# **0**

Pass rate

# **100%**

TC01 – Application URL validation

PASSED

TC02 – Webpage title validation

PASSED

TC03 – Login button validation

PASSED

TC04 – Sign-Up button validation

PASSED

TC05 – Registration page validation

PASSED

TC06 – Valid login

PASSED

TC07 – Invalid login

PASSED

TC08 – Navigation menu validation

PASSED

TC09 – Dobby Assistant validation

PASSED

TC10 – Logout functionality

PASSED

**Before submitting:** Verify that the folder structure and report filenames match your actual repository. I have documented all 10 test cases as passed based on your confirmation, without claiming that all supported browsers have been independently tested. The documentation also includes the actual challenges and solutions encountered during your automation development.
