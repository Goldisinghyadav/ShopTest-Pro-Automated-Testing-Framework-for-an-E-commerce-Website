# ShopTest Pro - Test Plan

## 1. Introduction
This Test Plan defines the scope, approach, resources, and schedule for the verification of the ShopTest Pro E-Commerce application. The target system is the SauceDemo demo e-commerce web application (https://www.saucedemo.com).

## 2. Scope of Testing
### 2.1. In-Scope (Functional & E2E)
- **Login Module**: Valid/invalid credentials, locked users, performance lag checks, blank fields.
- **Products Catalog**: Listings visibility, sorting features, details pages, image checking.
- **Cart Management**: Add/remove operations, counts sync, and shopping workflows.
- **Checkout Flow**: Billing forms validation, order cost summary math (taxes, totals), cancellations, order completions.
- **Database Backend**: Mock records queries, primary/foreign keys, uniqueness constraints, null columns verification.
- **REST API Subsystem**: GET, POST, PUT, DELETE operations, schema verification, registrations, headers, and latencies.

### 2.2. Out-of-Scope
- Third-party checkout payment gateway gateways (mocked).
- Multi-factor authentication systems.
- Production hosting configuration checks.

## 3. Test Schedule & Milestones
| Milestone | Description | Start Date | End Date | Status |
|---|---|---|---|---|
| M1: Planning | Define scope, draft Test Plan and Strategy | 2026-07-27 | 2026-07-27 | Completed |
| M2: Manual Prep | Draft 50+ manual test cases and RTM | 2026-07-27 | 2026-07-27 | Completed |
| M3: Automation | Build POM, write pytest tests (UI/API/DB) | 2026-07-27 | 2026-07-27 | In Progress |
| M4: Execution | Run test suites, compile Allure/HTML reports | 2026-07-27 | 2026-07-27 | Scheduled |
| M5: Reporting | Compile bug reports and execution summaries | 2026-07-27 | 2026-07-27 | Scheduled |

## 4. Test Environment Details
- **Test URL**: https://www.saucedemo.com
- **API URL**: https://reqres.in/api
- **Database Engine**: SQLite 3.x
- **Browsers**: Google Chrome (v115+), Mozilla Firefox (v110+), Microsoft Edge (v115+)
- **OS Platform**: Microsoft Windows 11 / Windows 10
- **Automation Runtime**: Python 3.13.1, Selenium 4.15+, Pytest 7.4+

## 5. Entry & Exit Criteria
### 5.1. Entry Criteria
- Test environment (web application and API URLs) is active.
- Project repositories, configurations, and utilities are generated.
- Test plan is approved.

### 5.2. Exit Criteria
- 100% of planned automated regression test scripts execute.
- Pass percentage of automated suites is >= 95%.
- All critical (Blocker/Critical/Major) defect reports are triaged and logged.
- HTML and Allure test reports are compiled.

## 6. Deliverables
- Test Plan & Strategy
- Requirement Traceability Matrix (RTM)
- 50+ Manual Test Cases
- Page Object Model Automated Suites (E2E UI, SQLite Database, REST API)
- Pytest HTML & Allure Execution Dashboards
- Bug Reports Log (15 detailed defects)
- Execution Log Records
