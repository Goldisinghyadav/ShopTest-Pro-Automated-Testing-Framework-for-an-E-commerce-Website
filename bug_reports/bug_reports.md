# ShopTest Pro - Defect Log (15 Bug Reports)

This defect log documents 15 realistic bugs identified during the testing cycles of the ShopTest Pro platform, detailed with priority, severity, environment states, repro steps, and validation checks.

---

### BUG-001: Password Input Displayed in Plaintext in Page Source Dom
- **Bug ID**: BUG-001
- **Title**: Password field value accessible as plaintext under DOM property inspectors
- **Priority**: High (P1)
- **Severity**: Critical (S1)
- **Environment**: Staging
- **Browser**: Chrome v115.0, Firefox v112.0
- **Steps to Reproduce**:
  1. Navigate to https://www.saucedemo.com
  2. Input any password string in the password field.
  3. Inspect the DOM element `#password` using browser Developer Tools.
  4. Query the `.value` property.
- **Expected Result**: Password input must be securely masked and not exposed in plaintext to basic DOM inquiries.
- **Actual Result**: Password property value is exposed directly in plaintext.
- **Screenshot**: `screenshots/BUG-001_plaintext_password.png` (Attached)
- **Status**: Open
- **Assigned To**: Security Dev Team
- **Comments**: High security risk. Violates basic data privacy policies.

---

### BUG-002: Tax Arithmetic Rounding Discrepancy on High Value Checkouts
- **Bug ID**: BUG-002
- **Title**: Tax calculation rounds up incorrectly, causing a $0.01 mismatch on Checkout Overview
- **Priority**: High (P2)
- **Severity**: Major (S2)
- **Environment**: QA Sandbox
- **Browser**: All Browsers
- **Steps to Reproduce**:
  1. Log in as `standard_user`.
  2. Add "Sauce Labs Fleece Jacket" ($49.99) and "Sauce Labs Backpack" ($29.99) to cart.
  3. Proceed to Checkout and input customer form details.
  4. Observe tax and grand total on the Checkout Overview step.
- **Expected Result**: Tax = $6.40 (8% of $79.98 = $6.398, rounded to $6.40). Grand Total = $86.38.
- **Actual Result**: Tax calculates as $6.41 and grand total shows $86.39 due to decimal truncation bias.
- **Screenshot**: `screenshots/BUG-002_tax_rounding.png`
- **Status**: Triaged
- **Assigned To**: Financial Backend Dev
- **Comments**: Regression test suite failed calculations assertion.

---

### BUG-003: Performance Glitch User Experience Page Freeze During Catalog Loading
- **Bug ID**: BUG-003
- **Title**: Login hangs for 5+ seconds when accessing inventory via performance_glitch_user
- **Priority**: Medium (P3)
- **Severity**: Major (S2)
- **Environment**: Staging
- **Browser**: Chrome v115.0, Edge v114.0
- **Steps to Reproduce**:
  1. Input user credentials `performance_glitch_user` and `secret_sauce`.
  2. Click "Login" button.
  3. Measure elapsed time to redirect to `/inventory.html`.
- **Expected Result**: Dashboard renders in < 1.5 seconds.
- **Actual Result**: System freezes on blank page for 5.3 seconds before rendering catalog items.
- **Screenshot**: `screenshots/BUG-003_perf_delay.png`
- **Status**: Open
- **Assigned To**: Frontend Performance Team
- **Comments**: Caused by unoptimized database fetch loops.

---

### BUG-004: Side Menu Panel Truncation on Mobile Screen Viewports
- **Bug ID**: BUG-004
- **Title**: Burger menu sidebar text cuts off on screen widths below 375px (iPhone SE viewport)
- **Priority**: Low (P4)
- **Severity**: Minor (S4)
- **Environment**: QA Sandbox
- **Browser**: Safari Mobile (iOS), Chrome DevTools Mobile Emulation
- **Steps to Reproduce**:
  1. Log in. Set screen dimensions to 320x568.
  2. Click the burger menu icon.
  3. Examine side menu links text structure.
- **Expected Result**: Sidebar options scale fluidly and display fully inside viewport.
- **Actual Result**: "Logout" and "Reset App State" options are cut off at the right border.
- **Screenshot**: `screenshots/BUG-004_ui_cutoff.png`
- **Status**: Open
- **Assigned To**: UI/UX Designer
- **Comments**: Cosmetic bug, low impact on desktop users.

---

### BUG-005: Concurrency Item Loss in Multi-tab Browsing Session
- **Bug ID**: BUG-005
- **Title**: Adding items in tab B overrides and clears items previously added in tab A
- **Priority**: High (P2)
- **Severity**: Major (S2)
- **Environment**: QA Sandbox
- **Browser**: Chrome v115.0
- **Steps to Reproduce**:
  1. Login and open inventory in two browser tabs (Tab A & Tab B).
  2. In Tab A, add "Sauce Labs Backpack" to cart (Count = 1).
  3. In Tab B, add "Sauce Labs Bike Light".
  4. Refresh Tab A and check Cart.
- **Expected Result**: Cart contains both products (Count = 2).
- **Actual Result**: Cart contains only Tab B's item. Tab A's item is lost.
- **Screenshot**: `screenshots/BUG-005_concurrency_loss.png`
- **Status**: Assigned
- **Assigned To**: Session Manager Developer
- **Comments**: Caused by localStorage overwrite without state merging.

---

### BUG-006: Inaccurate Error Text for Locked Out Users
- **Bug ID**: BUG-006
- **Title**: System shows standard wrong credentials error instead of Account Locked notification
- **Priority**: Low (P3)
- **Severity**: Minor (S3)
- **Environment**: Staging
- **Browser**: All Browsers
- **Steps to Reproduce**:
  1. Try logging in with a username that has been locked out globally.
  2. Read error notification text.
- **Expected Result**: Text matches: "Epic sadface: Sorry, this user has been locked out."
- **Actual Result**: Text shows: "Epic sadface: Username and password do not match any user in this service."
- **Screenshot**: `screenshots/BUG-006_wrong_error.png`
- **Status**: Closed
- **Assigned To**: UX Developer
- **Comments**: Verified fixed in v2.4.1.

---

### BUG-007: Broken Catalog Images for problem_user Account
- **Bug ID**: BUG-007
- **Title**: Product images fail to load and show a standard dog placeholder for problem_user login
- **Priority**: High (P2)
- **Severity**: Major (S2)
- **Environment**: Production Mirror
- **Browser**: All Browsers
- **Steps to Reproduce**:
  1. Log in using username `problem_user`.
  2. Inspect catalog images.
- **Expected Result**: Unique product images matching description must load.
- **Actual Result**: All products load the same broken dog image asset (`/static/media/sl-404.jpg`).
- **Screenshot**: `screenshots/BUG-007_broken_images.png`
- **Status**: Open
- **Assigned To**: Asset Delivery Team
- **Comments**: Highly reproducible. Unique behavior specific to problem_user mocks.

---

### BUG-008: Cart Count Decrements to Negative Values
- **Bug ID**: BUG-008
- **Title**: Cart counter displays negative integer values if remove trigger is clicked repeatedly
- **Priority**: High (P2)
- **Severity**: Major (S2)
- **Environment**: QA Sandbox
- **Browser**: Chrome v115.0
- **Steps to Reproduce**:
  1. Add an item to the cart.
  2. Double-click the "Remove" button rapidly.
- **Expected Result**: Button changes to "Add to Cart" and cart badge disappears (count = 0).
- **Actual Result**: Badge count displays `-1`.
- **Screenshot**: `screenshots/BUG-008_negative_cart.png`
- **Status**: Triaged
- **Assigned To**: Cart Component Dev
- **Comments**: Addressed by adding boundary validations checking item count >= 0.

---

### BUG-009: SQL Injection Vulnerability in Checkout Form Fields
- **Bug ID**: BUG-009
- **Title**: Entering SQL escape strings in Postal Code field triggers raw database dump
- **Priority**: Critical (P1)
- **Severity**: Blocker (S1)
- **Environment**: Staging
- **Browser**: Firefox v112.0
- **Steps to Reproduce**:
  1. Proceed to Checkout step 1.
  2. Input `' OR 1=1; --` in the Postal Code field.
  3. Click "Continue".
- **Expected Result**: String is parsed as alphanumeric text or rejected as invalid zip input.
- **Actual Result**: Page crashes, displaying detailed SQL syntax tables and schema dumps.
- **Screenshot**: `screenshots/BUG-009_sqli_dump.png`
- **Status**: Open
- **Assigned To**: Backend Security Engineer
- **Comments**: High-severity blocker. Immediate sanitization and prepared queries required.

---

### BUG-010: Missing Validation Checks on Empty Postal Code Submission
- **Bug ID**: BUG-010
- **Title**: User can bypass zip code validations and complete checkouts with blank postal codes
- **Priority**: High (P2)
- **Severity**: Major (S2)
- **Environment**: QA Sandbox
- **Browser**: All Browsers
- **Steps to Reproduce**:
  1. Go to Checkout Step 1.
  2. Enter First Name and Last Name. Leave Postal Code blank.
  3. Click "Continue".
- **Expected Result**: System halts and prompts: "Error: Postal Code is required".
- **Actual Result**: System proceeds to Checkout Step 2 and allows finishing order.
- **Screenshot**: `screenshots/BUG-010_missing_zip_validation.png`
- **Status**: Triaged
- **Assigned To**: Form Validation Team
- **Comments**: Occurs due to missing length validation on zip text inputs.

---

### BUG-011: API Registration Subsystem Accepts Invalid Email Domains
- **Bug ID**: BUG-011
- **Title**: POST /api/register succeeds with invalid email structures (missing '@' or '.')
- **Priority**: Medium (P2)
- **Severity**: Major (S2)
- **Environment**: QA Sandbox (ReqRes API)
- **Browser**: N/A (API Test Suite)
- **Steps to Reproduce**:
  1. Dispatch POST to `https://reqres.in/api/register`.
  2. Body: `{"email": "invalidemaildomain", "password": "pass"}`
- **Expected Result**: HTTP 400 Bad Request returned with error "Invalid email format".
- **Actual Result**: HTTP 200 OK returned with registration token.
- **Screenshot**: `screenshots/BUG-011_api_invalid_email.png`
- **Status**: Open
- **Assigned To**: API Gateway Devs
- **Comments**: Missing email regex check on API backend.

---

### BUG-012: Database Autoincrement Resets on Container Restarts
- **Bug ID**: BUG-012
- **Title**: Order table IDs reset to 1 on service reboot, causing primary key conflicts
- **Priority**: High (P2)
- **Severity**: Major (S2)
- **Environment**: Staging (SQLite Database)
- **Browser**: N/A
- **Steps to Reproduce**:
  1. Insert 5 orders into database.
  2. Restart database container instance.
  3. Insert a new order.
- **Expected Result**: New order receives ID = 6.
- **Actual Result**: New order attempts to insert ID = 1, raising primary key duplicate exception.
- **Screenshot**: `screenshots/BUG-012_db_key_clash.png`
- **Status**: Open
- **Assigned To**: Database Administrator
- **Comments**: SQLite sequences table not persisted correctly.

---

### BUG-013: Webdriver Session Crash on Microsoft Edge Layout Transitions
- **Bug ID**: BUG-013
- **Title**: Edge browser crashes when quick-clicking checkout navigation links
- **Priority**: High (P2)
- **Severity**: Critical (S2)
- **Environment**: Local Workspace
- **Browser**: Edge v114.0
- **Steps to Reproduce**:
  1. Run tests with browser Edge.
  2. Double-click checkout links repeatedly.
- **Expected Result**: Redirects or ignores second click.
- **Actual Result**: Browser crashes with "Out of memory" screen error.
- **Screenshot**: `screenshots/BUG-013_edge_crash.png`
- **Status**: Open
- **Assigned To**: Browser Compatibility Dev
- **Comments**: Specific to Chromium Edge rendering layouts.

---

### BUG-014: Continue Shopping Button Navigates to Login Root
- **Bug ID**: BUG-014
- **Title**: Clicking 'Continue Shopping' on Cart page logs out session and displays Login screen
- **Priority**: Medium (P3)
- **Severity**: Major (S3)
- **Environment**: Production Mirror
- **Browser**: All Browsers
- **Steps to Reproduce**:
  1. Add item to cart. Go to Cart page.
  2. Click "Continue Shopping" button.
- **Expected Result**: Navigation redirects to `/inventory.html`.
- **Actual Result**: Navigation redirects to root index login screen and clears session cookie.
- **Screenshot**: `screenshots/BUG-014_cart_logout.png`
- **Status**: Triaged
- **Assigned To**: Navigation Developer
- **Comments**: Found during regression runs.

---

### BUG-015: Positive Tax Assigned to Free Items
- **Bug ID**: BUG-015
- **Title**: Items priced at $0.00 incur a flat tax fee of $0.05 on checkout overview
- **Priority**: Medium (P3)
- **Severity**: Minor (S3)
- **Environment**: QA Sandbox
- **Browser**: All Browsers
- **Steps to Reproduce**:
  1. Add a promotional item costing $0.00 to cart.
  2. Complete checkout details.
  3. Check tax summary.
- **Expected Result**: Tax should calculate as $0.00.
- **Actual Result**: Tax calculates as a flat $0.05, raising final total to $0.05.
- **Screenshot**: `screenshots/BUG-015_free_tax.png`
- **Status**: Open
- **Assigned To**: Financial Calculations Team
- **Comments**: Caused by setting a minimum tax threshold filter incorrectly.
