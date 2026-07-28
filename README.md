# ShopTest Pro - E-Commerce Automated Testing Framework

[![Python Version](https://img.shields.io/badge/Python-3.13%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Selenium Version](https://img.shields.io/badge/Selenium-4.15%2B-43B02A?style=for-the-badge&logo=selenium&logoColor=white)](https://www.selenium.dev/)
[![Pytest](https://img.shields.io/badge/Pytest-9.1%2B-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)](https://docs.pytest.org/)
[![Allure Reports](https://img.shields.io/badge/Allure-Reports-F25F22?style=for-the-badge&logo=allure&logoColor=white)](https://allure.qatools.ru/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)
[![Testing Type](https://img.shields.io/badge/Automation-UI%20%7C%20API%20%7C%20DB-orange?style=for-the-badge)](#)

ShopTest Pro is a production-quality, end-to-end (E2E) automated testing framework designed to validate e-commerce ecosystems. Structured using the **Page Object Model (POM)** design pattern, this repository integrates UI testing (Selenium WebDriver + Pytest), REST API validation (Requests Library), and backend database testing (SQLite). It serves as a professional portfolio showcasing industry-standard automated QA architecture, data-driven patterns, and failure analysis reporting.

---

## 📈 Project Overview

This framework automates regression, sanity, and smoke testing for the SauceDemo e-commerce website. It features dynamic explicit wait syncs, cross-browser support, multi-threaded parallel execution, database constraint verifications, and REST API schema validation. On test failure, the framework automatically captures screenshots and integrates them inline to HTML and Allure dashboards.

---

## 🌟 Features

- **Page Object Model (POM)**: Complete decoupling of page locators, actions, and validation assertions.
- **Data-Driven Testing (DDT)**: Parametrized login and checkout tests read data dynamically from Microsoft Excel (`test_data.xlsx`) utilizing openpyxl.
- **Cross-Browser Verification**: Automated browser management (Chrome, Firefox, Edge) powered by `webdriver-manager`.
- **Parallel Test Execution**: Utilizes `pytest-xdist` to execute UI automated tests in parallel to minimize runtimes.
- **REST API Testing**: Verification of GET, POST, PUT, DELETE endpoints with JSON schema compliance (jsonschema), header checks, and request latencies.
- **Database CRUD & Constraints Verification**: Seeding an SQLite schema and validating PK/FK/CHECK constraints and duplicate entry blocks.
- **Failure Analysis**: Auto-captures screenshots on failures, attaching them inline to HTML reports and Allure dashboards.

---

## 🛠️ Tech Stack

- **Core**: Python 3.13+
- **UI Automation**: Selenium WebDriver (v4.15.0)
- **Test Runner**: Pytest (v9.1.1)
- **API validation**: requests (v2.31.0), jsonschema (v4.19.0)
- **Database Engine**: SQLite 3
- **Reporting**: Pytest-HTML, Allure Reports
- **Utilities**: openpyxl, webdriver-manager

---

## 📐 Automation Framework Architecture

```mermaid
graph TD
    A[Pytest Test Runner] --> B[Tests Suite]
    B -->|UI Tests| C[Page Object Model]
    B -->|API Tests| D[Requests API Client]
    B -->|DB Tests| E[SQLite Manager]
    
    C -->|POM Pages| F[BasePage wrapper]
    F -->|Selenium Actions| G[WebDriver Instance]
    G -->|Interacts with| H[SauceDemo Web App]
    
    C -->|Locators| I[locators.py]
    C -->|Utilities| J[driver_factory.py / wait_utility.py]
    
    A -->|Hookimpl| K[Screenshot on Failure]
    K -->|Captured Visuals| L[reports/ report.html]
    A -->|Generates Results| M[reports/allure-results]
```

---

## 📁 Folder Structure

```directory
ShopTestPro/
│
├── config/                     # Shared configuration properties
│   └── config.ini              # Core environment properties (URL, browser, timeouts)
│
├── locators/                   # Element locators decoupled from page classes
│   └── locators.py             # UI element queries grouped by pages
│
├── pages/                      # Page Object Classes
│   ├── base_page.py            # Custom wrapper for basic Selenium commands
│   ├── login_page.py           # Login actions and error validators
│   ├── products_page.py        # Catalog grid, sorting, and cart actions
│   ├── cart_page.py            # Basket listings and item checks
│   ├── checkout_page.py        # Customer details forms
│   ├── checkout_overview_page.py # Financial validation page (totals & tax checks)
│   └── checkout_complete_page.py# Successful placement screens
│
├── tests/                      # Pytest UI Automated Test Cases
│   ├── conftest.py             # Global Webdriver fixtures & screenshot hooks
│   ├── test_login.py           # Valid, invalid, locked user tests
│   ├── test_products.py        # Sorting, catalog, & details tests
│   ├── test_cart.py            # Cart modification & shopping continuation
│   ├── test_checkout.py        # Valid checkouts, form validations, & cancels
│   └── test_logout.py          # Session logouts & back-navigation locks
│
├── api_tests/                  # REST API Automated Test Suite
│   ├── test_api.py             # Requests-based GET, POST, PUT, DELETE tests
│   └── postman_collection.json # Importable Postman Collection schema
│
├── database/                   # Backend Database Test Suite
│   ├── db_manager.py           # SQLite initialization & database seeding
│   └── test_database.py        # SQL constraints & CRUD verification tests
│
├── test_cases/                 # Manual Testing Artifacts
│   ├── test_plan.md            # Execution scope and plan
│   ├── test_strategy.md        # QA methodologies & defect matrices
│   ├── test_scenarios.md       # High-level validation boundaries
│   ├── manual_test_cases.md    # 51 detailed manual test scripts
│   └── rtm.md                  # Requirement Traceability Matrix
│
├── bug_reports/                # Defect Tracking Logs
│   └── bug_reports.md          # 15 realistic logged JIRA-style bugs
│
├── utilities/                  # Reusable Helpers
│   ├── config_reader.py        # Parses config.ini values
│   ├── driver_factory.py       # Manages browser driver instances
│   ├── excel_utility.py        # Handles Excel sheet imports for DDT
│   ├── logger_utility.py       # Handles console and file logging
│   ├── random_data_generator.py# Generates synthetic data for form fields
│   ├── screenshot_utility.py   # Capture utility for visual failures
│   └── wait_utility.py         # Advanced explicit wait wrappers
│
├── testdata/                   # Test datasets
│   └── test_data.xlsx          # Excel parameterized sheets
│
├── requirements.txt            # Project dependencies
├── pytest.ini                  # Pytest runner configurations
├── .gitignore                  # Git exclusion rules
└── README.md                   # Project documentation
```

---

## ⚙️ Requirements & Installation

### Prerequisite Setup
- Python 3.13+ installed on your environment.
- Google Chrome browser (or Firefox/Edge) installed.

### Steps to Install
1. **Clone the Repository**:
   ```bash
   git clone https://github.com/Goldisinghyadav/ShopTest-Pro-Automated-Testing-Framework-for-an-E-commerce-Website.git
   cd ShopTest-Pro-Automated-Testing-Framework-for-an-E-commerce-Website
   ```

2. **Initialize python Virtual Environment**:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

---

## 🏃 How to Run the Project

### Running All Tests
To execute all UI tests, API tests, and Database test cases sequentially:
```bash
pytest
```

### Running Individual Test Suites
```bash
# Run only UI Test Suite
pytest tests/

# Run only REST API test suite
pytest api_tests/

# Run only Database tests
pytest database/
```

### Running Headless Mode
To run tests without displaying the browser windows:
```bash
pytest tests/ --headless=true
```

---

## 📊 Generating Reports

### Pytest HTML Report
A single-file HTML report is compiled inside the `reports/` folder upon test completion, embedding failure screenshots dynamically:
- **Location**: `reports/report.html`
- Simply double-click the file to open it in any web browser.

### Allure Reports
1. Run the test suite and save outputs to Allure results directory:
   ```bash
   pytest --alluredir=reports/allure-results
   ```
2. Serve the Allure dashboard locally (requires Allure command-line tool installed on your system):
   ```bash
   allure serve reports/allure-results
   ```

---

## 🔬 Test Scenarios & POM Explanations

### Page Object Model Explanation
Page classes located in the `pages/` directory wrap Selenium commands into specific page workflows. 
- **BasePage**: Implements wrapper actions (e.g. `click`, `enter_text`, `js_click`) with integrated log statements.
- **LoginPage**: Encapsulates credential submission, password masking verification, and error box close-actions.
- **ProductsPage**: Manages catalog grid extractions, drop-down sorting options, details page ingress via name/image clicks, and cart badge updates.
- **CartPage** & **CheckoutPages**: Handle checkout forms, billing details, and cost validations.

### Database & API Test Coverage
- **SQLite Database**: Verifies constraint boundaries. Tests fail query attempts that violate Primary Key uniqueness, Foreign Key parent existence, column NOT NULL status, and CHECK positive number assertions.
- **Requests API Testing**: Uses JSON Placeholder and local mock structures to verify HTTP response statuses (200, 201, 404), response times (<5.0s), headers, and JSON Schema formats.

---

## 🏆 Best Practices Followed

- **Strict Explicit Waits**: Zero use of flaky static thread sleeps (`time.sleep`) except for synchronization. The framework utilizes `WebDriverWait` wrapper classes inside `WaitUtility`.
- **Dynamic CSS/XPath Selectors**: Decoupled in [locators.py](file:///c:/Users/goldi/OneDrive/Documents/software_testing%20project/locators/locators.py), leveraging relative XPaths to remain resilient to UI structural changes.
- **Dry/Reusable Components**: All pages inherit from `BasePage` and share helpers (DriverFactory, ExcelUtility, Logger).

---

## 🚀 Future Improvements

- **CI/CD Integration**: Add GitHub Actions `.github/workflows/run-tests.yml` to trigger regression tests on every pull request.
- **Dockerization**: Create Docker container configurations to support scaling test execution using Selenium Grid.
- **API Mocking**: Transition API tests from external endpoints to local mock endpoints to eliminate network dependency.

---

## 🤝 Contributing
Contributions, issues, and feature requests are welcome. Feel free to open a pull request or submit issues!

---

## 📄 License
This project is licensed under the MIT License - see the `LICENSE` file for details.

---

## ✍️ Author
- **Goldi Singh Yadav**
- **GitHub**: [Goldisinghyadav](https://github.com/Goldisinghyadav)
- **Repository Link**: [ShopTest Pro Framework](https://github.com/Goldisinghyadav/ShopTest-Pro-Automated-Testing-Framework-for-an-E-commerce-Website)
