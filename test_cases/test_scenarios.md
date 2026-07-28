# ShopTest Pro - Test Scenarios

This document outlines high-level test scenarios categorized by application module.

## 1. Login Module Scenarios
- **TS_LOG_01**: Verify login with valid standard credentials.
- **TS_LOG_02**: Verify login failure with invalid username or password.
- **TS_LOG_03**: Verify error handling for empty username or empty password fields.
- **TS_LOG_04**: Verify login behavior for locked out user accounts.
- **TS_LOG_05**: Verify system performance and loading times for performance glitch accounts.
- **TS_LOG_06**: Verify password input masking for privacy.

## 2. Products Module Scenarios
- **TS_PRD_01**: Verify visibility and alignment of all product listings.
- **TS_PRD_02**: Verify product sorting catalog filtering (Alphabetical A-Z/Z-A, Price Low-High/High-Low).
- **TS_PRD_03**: Verify detailed view page contents (title, price, image, descriptions).
- **TS_PRD_04**: Verify loading status of product images (detect broken images).
- **TS_PRD_05**: Verify adding a single or multiple items to the cart from inventory catalog.
- **TS_PRD_06**: Verify item removal from inventory catalog page (reverts add to cart button).

## 3. Cart Module Scenarios
- **TS_CRT_01**: Verify that cart page lists correct products added with their correct quantities.
- **TS_CRT_02**: Verify removal of items directly from the cart page.
- **TS_CRT_03**: Verify continue shopping navigation resets to inventory catalog page.
- **TS_CRT_04**: Verify cart badge counts matches items listed on the page.

## 4. Checkout & Payment Module Scenarios
- **TS_CHK_01**: Verify checkout flow with complete valid customer details.
- **TS_CHK_02**: Verify form validation error triggers for blank First Name, Last Name, or Postal Code.
- **TS_CHK_03**: Verify cancelling checkout step 1 returns the user to the cart page.
- **TS_CHK_04**: Verify cancelling checkout overview step 2 returns the user to the inventory catalog.
- **TS_CHK_05**: Verify financial arithmetic: item subtotal matches sum of item prices.
- **TS_CHK_06**: Verify tax percentage is added correctly and order total equals subtotal + tax.
- **TS_CHK_07**: Verify finish order completion screen messaging and navigation back home.

## 5. Logout Module Scenarios
- **TS_OUT_01**: Verify secure session termination via sidebar menu logout.
- **TS_OUT_02**: Verify direct URL blocks: logged-out sessions cannot access inventory.html directly.

## 6. Database Subsystem Scenarios
- **TS_DB_01**: Verify database SELECT queries retrieve accurate static table records.
- **TS_DB_02**: Verify database records INSERT, UPDATE, and DELETE execution.
- **TS_DB_03**: Verify Primary Key (PK) duplicate restrictions.
- **TS_DB_04**: Verify Foreign Key (FK) relational references are validated during order insertions.
- **TS_DB_05**: Verify NOT NULL constraints prevent blank fields in essential tables.
- **TS_DB_06**: Verify CHECK constraint prevents negative prices or negative stock items.

## 7. REST API Subsystem Scenarios
- **TS_API_01**: Verify retrieving multiple users (GET) lists correct pagination.
- **TS_API_02**: Verify schema structure validation on single user queries (GET).
- **TS_API_03**: Verify API 404 response for user records that do not exist.
- **TS_API_04**: Verify creation of user records (POST) returning 21 Created.
- **TS_API_05**: Verify updating user details (PUT) returning 200 OK.
- **TS_API_06**: Verify record removals (DELETE) returning 204 No Content.
- **TS_API_07**: Verify user auth tokens on successful registration actions.
- **TS_API_08**: Verify bad request status (400) for incomplete auth registration payloads.
