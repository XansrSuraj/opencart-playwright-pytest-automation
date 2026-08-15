# Playwright Pytest Automation Framework

A scalable UI test automation framework built using **Python, Playwright, and Pytest**, following the **Page Object Model (POM)** design pattern.

## 🛠 Tech Stack

* **Python**
* **Playwright**
* **Pytest**
* **Page Object Model (POM)**
* **Pytest HTML Reports**
* **Allure Reports**
* **GitHub Actions** for CI/CD

## ✨ Features

* Page Object Model (POM) architecture
* Reusable Pytest fixtures
* Centralized configuration
* Smoke and regression test markers
* Automatic screenshot capture on test failure
* Playwright tracing
* HTML test reports
* Allure reporting
* Cross-browser automation support
* CI/CD execution using GitHub Actions

## 📁 Project Structure

```text
project/
│
├── pages/
│   ├── homepage.py
│   ├── login.py
│   ├── dashboard.py
│   └── cartpage.py
│
├── tests/
│   ├── test_login.py
│   └── test_checkout.py
│
├── reports/
│   └── screenshots/
│
├── conftest.py
├── config.py
├── pytest.ini
├── requirements.txt
├── README.md
│
└── .github/
    └── workflows/
        └── playwright.yml
```

## ⚙️ Setup

### 1. Clone the repository

```bash
git clone <repository-url>
cd <project-folder>
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Activate it on macOS/Linux:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Playwright browsers

```bash
playwright install
```

## ▶️ Running Tests

Run all tests:

```bash
pytest
```

Run smoke tests:

```bash
pytest -m smoke
```

Run regression tests:

```bash
pytest -m regression
```

Run tests in headed mode:

```bash
pytest --headed
```

## 📊 HTML Report

Generate an HTML report:

```bash
pytest --html=reports/report.html --self-contained-html
```

The generated report will be available at:

```text
reports/report.html
```

Screenshots are automatically captured when a test fails.

## 📈 Allure Report

Run tests and generate Allure results:

```bash
pytest --alluredir=allure-results
```

View the Allure report:

```bash
allure serve allure-results
```

## 🏷 Pytest Markers

Tests can be categorized using markers:

```python
@pytest.mark.smoke
def test_login():
    pass
```

```python
@pytest.mark.regression
def test_checkout():
    pass
```

Run a specific category:

```bash
pytest -m smoke
```

## 🔍 Playwright Trace

Playwright tracing can be used to debug failed tests.

Example:

```bash
pytest --tracing=retain-on-failure
```

Open a generated trace:

```bash
playwright show-trace trace.zip
```

## 🧪 Test Coverage

The framework currently covers:

* User login flow
* Product selection
* Add to cart
* Shopping cart validation
* Checkout flow
* Address details
* Additional smoke and regression scenarios

## 🚀 CI/CD

GitHub Actions is configured to automatically:

1. Checkout the source code
2. Set up Python
3. Install project dependencies
4. Install Playwright Chromium
5. Execute Pytest tests
6. Generate test reports
7. Upload reports and failure screenshots as artifacts

The pipeline runs automatically on pushes and pull requests to the `main` branch.

## 🔐 Test Credentials

Sensitive information such as usernames and passwords should **not** be committed to the repository.

Use environment variables or GitHub Actions Secrets instead.

Example:

```python
import os

EMAIL = os.getenv("TEST_EMAIL")
PASSWORD = os.getenv("TEST_PASSWORD")
```

## 👤 Author

**Suraj**


