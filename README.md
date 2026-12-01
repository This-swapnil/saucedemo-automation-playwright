# saucedemo-automation-playwright

This repository contains an automated test suite for the SauceDemo web application. The project is designed to verify the functionality of the e-commerce platform using <b>Playwright, Python, and Pytest.</b>

The framework follows the <b>Page Object Model (POM)</b> design pattern to maintain a clean, reusable, and scalable test architecture. It provides end-to-end test coverage for critical features such as login, product browsing, cart operations, and checkout.

## 🛠️ Setup & Installation

### 🔧 Prerequisites
Make sure the following tools are installed on your system before running the tests:
| Tool                | Version                    | Descirption                         |
|---------------------|----------------------------|-------------------------------------|
| Python              | 3.10+                      | Required to write and execute tests |
| Git                 | Latest                     | To clone the repository             |
| Playwright          | Latest                     | Browser automation framework        |
| Pytest              | Latest                     | Test execution and management       |
| Chrome/Chromium     | Latest version recommended | Browser for test execution          |

# 📥 Installation
**1. Clone the repository**
```bash
https://github.com/This-swapnil/saucedemo-automation-playwright.git
```
**2. Navigate to the project folder**

```bash
cd saucedemo-automation-playwright
```
**3. Create and activate a virtual environment**

```bash
python -m venv .venv
```

For Linux / macOS:

```bash
source .venv/bin/activate
```

For Windows:

```bash
.venv\Scripts\activate
```
**4. Install project dependencies**

```bash
pip install -r requirements.txt
```

**5. Install Playwright browsers**

```bash
playwright install
```

To install only Chromium:

```bash
playwright install chromium
```

## ▶️ Running Tests

### Run the entire test suite

```bash
pytest
```

### Run a specific test file

```bash
pytest tests/test_login.py
```

### Run tests using markers

```bash
pytest -m smoke
```

### Run tests with Allure reporting

```bash
pytest --alluredir=reports/allure-results
```

### Generate and open the Allure report

```bash
allure serve reports/allure-results
```

## 📌 Features Covered

- ✅ Valid and invalid login scenarios
- 🛒 Add and remove products from the shopping cart
- 🔎 Product details page verification
- 📦 Checkout workflow automation
- 🧾 Order summary validation
- 🚫 Error handling and edge cases
- 📸 Screenshot capture on test failure
- 🎥 Playwright video recording and tracing
- 🔧 Configurable test environment
- 🔄 Reusable page objects and test fixtures

## 🚀 Technologies Used

- **Programming Language:** Python
- **Automation Framework:** Playwright
- **Test Framework:** Pytest
- **Design Pattern:** Page Object Model (POM)
- **Reporting:** Allure Reports
- **Logging:** Python Logging
- **Browser Automation:** Chromium

## 📊 Test Reports & Screenshots

After test execution, reports and test artifacts are generated in the configured `reports/` directory.

The framework supports:

- Allure test reports with pass/fail status
- Test execution logs
- Screenshots captured on test failure
- Playwright trace files for debugging
- Video recordings of test execution, when enabled

These artifacts help identify failures, investigate flaky tests, and debug browser automation issues.

## 📁 Project Structure

```text
saucedemo-automation-playwright/
│
├── PageObjects/
│   ├── __init__.py
│   ├── base_page.py
│   ├── login_page.py
│   ├── product_list_page.py
│   ├── product_details_page.py
│   ├── Cart_Page.py
│   ├── Checkout_Form_Page.py
│   ├── Checkout_Page.py
│   └── Checkout_Complete_Page.py
│
├── reports/
│
├── testData/
│   ├── user_credentials.py
│   └── usercredentials.xlsx
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_login.py
│   ├── test_products_page.py
│   ├── test_product_details_page.py
│   ├── test_cart_page.py
│   ├── test_checkout_form_page.py
│   ├── test_checkout_overview_page.py
│   └── test_checkout_complete_page.py
│
├── utilities/
│   └── base_class.py
│
├── .gitignore
├── pytest.ini
├── README.md
└── requirements.txt
```

## 🎯 Project Objective

The objective of this project is to demonstrate practical experience in web application test automation using Playwright and Python.

It showcases the implementation of a maintainable automation framework with reusable page objects, structured test execution, logging, reporting, and failure debugging capabilities.