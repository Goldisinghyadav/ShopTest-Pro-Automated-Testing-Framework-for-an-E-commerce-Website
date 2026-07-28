# ShopTest Pro - Test Strategy

This document outlines the testing methodology, test execution types, defect life cycle, and automation guidelines for the ShopTest Pro E-Commerce application.

## 1. Testing Methodology
We adopt an Agile-driven, automation-first testing approach. Every iteration includes defining requirements, manual exploratory sessions, automation script development, and regular regression runs.

## 2. Testing Types & Coverage

### 2.1. Smoke Testing
- **Goal**: Validate critical application paths (e.g. valid login, checkout completion) to verify environment stability.
- **Trigger**: Run on every deployment or major environment shift.
- **Execution**: Selected automated scripts tagged with `@pytest.mark.smoke`.

### 2.2. Sanity Testing
- **Goal**: Verify immediate bug fixes or minor code changes do not break core functionality in targeted modules (e.g. cart modifications).
- **Execution**: Focused manual/automated test scopes on impacted files.

### 2.3. Regression Testing
- **Goal**: Full regression check to verify that new code additions did not impact existing catalog listings, checkouts, or APIs.
- **Execution**: All automated test cases tagged with `@pytest.mark.regression`, run overnight or before releases.

### 2.4. Functional Testing
- **Goal**: Detailed verification of login validations, sorting, details layouts, tax calculations, and error flows.
- **Execution**: 50+ manual test cases and automated scripts.

### 2.5. Non-functional Testing
- **Goal**: Check basic security (direct URL blocks) and performance (response time latency metrics on API and performance glitch user).
- **Execution**: Automated timers, API response time checks, and unauthorized navigation redirection assertions.

## 3. Defect Severity & Priority Matrix

| Level | Severity (System Impact) | Priority (Fix Speed) |
|---|---|---|
| **Blocker / P1** | Total system failure (e.g., login crash, checkout server crash). No workaround. | Resolve immediately. Prevents further testing. |
| **Critical / P2** | Severe functional failures (e.g., tax calculation math error, items missing from cart). Workaround exists. | Resolve within 24-48 hours. High impact to business. |
| **Major / P3** | Standard feature failures (e.g., sorting names fails, images broken). | Resolve before release. |
| **Minor / P4** | Aesthetic or minor layout issues (e.g., font alignment, small grammar typos). | Resolve as backlog permits. |

## 4. Defect Life Cycle
```
[ New ] -> [ Open ] -> [ Assigned ] -> [ Test / Fix ] -> [ Verified ] -> [ Closed ]
                                             |
                                             v
                                        [ Reopened ]
```

## 5. Test Metrics & KPIs
- **Defect Density**: Number of defects identified per module.
- **Automation Coverage**: Target >= 85% of standard functional test cases automated.
- **Pass Rate**: Target >= 95% pass percentage for regression runs.
- **Execution Latency**: Average API call elapsed time < 2.0 seconds.
