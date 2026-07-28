# ShopTest Pro - Manual Test Cases (50+ Suite)

This document contains 51 functional and non-functional manual test cases covering the entire user journey of the ShopTest Pro e-commerce platform.

---

## 1. Login Module (10 Test Cases)

| Test ID | Title | Test Type | Preconditions | Steps | Expected Result |
|---|---|---|---|---|---|
| **TC_LOG_01** | Valid Login | Smoke | Application URL is open. User is not logged in. | 1. Enter `standard_user` in Username.<br>2. Enter `secret_sauce` in Password.<br>3. Click "Login". | Navigated to inventory catalog page. Products list is displayed. |
| **TC_LOG_02** | Invalid Username | Regression | Application URL is open. | 1. Enter `invalid_user` in Username.<br>2. Enter `secret_sauce` in Password.<br>3. Click "Login". | Error message displayed: "Epic sadface: Username and password do not match any user in this service". |
| **TC_LOG_03** | Invalid Password | Regression | Application URL is open. | 1. Enter `standard_user` in Username.<br>2. Enter `wrong_password` in Password.<br>3. Click "Login". | Error message displayed: "Epic sadface: Username and password do not match any user in this service". |
| **TC_LOG_04** | Locked Out User | Sanity | Application URL is open. | 1. Enter `locked_out_user` in Username.<br>2. Enter `secret_sauce` in Password.<br>3. Click "Login". | Error message displayed: "Epic sadface: Sorry, this user has been locked out." |
| **TC_LOG_05** | Empty Username | Regression | Application URL is open. | 1. Leave Username blank.<br>2. Enter `secret_sauce` in Password.<br>3. Click "Login". | Error message displayed: "Epic sadface: Username is required". |
| **TC_LOG_06** | Empty Password | Regression | Application URL is open. | 1. Enter `standard_user` in Username.<br>2. Leave Password blank.<br>3. Click "Login". | Error message displayed: "Epic sadface: Password is required". |
| **TC_LOG_07** | Performance Glitch Login | Regression | Application URL is open. | 1. Enter `performance_glitch_user` in Username.<br>2. Enter `secret_sauce` in Password.<br>3. Click "Login". | Login succeeds, but loading/rendering is delayed (approx. 5 seconds lag observed). |
| **TC_LOG_08** | Username Case Sensitivity | Regression | Application URL is open. | 1. Enter `Standard_User` (uppercase S/U) in Username.<br>2. Enter `secret_sauce` in Password.<br>3. Click "Login". | Error message: "Username and password do not match any user in this service" (cases must match). |
| **TC_LOG_09** | Password Input Masking | Sanity | Application URL is open. | 1. Type character strings into the Password text field. | Input string is masked with dots/bullets for privacy. |
| **TC_LOG_10** | Error Container Close Button | Regression | Error container is active. | 1. Enter empty credentials.<br>2. Click "Login".<br>3. Click the "x" close button on error container. | The error container and error highlight stylings disappear. |

---

## 2. Products Catalog Module (10 Test Cases)

| Test ID | Title | Test Type | Preconditions | Steps | Expected Result |
|---|---|---|---|---|---|
| **TC_PRD_01** | Verify Catalog Listings | Smoke | User is logged in. | 1. Verify item names, descriptions, and prices are loaded. | 6 default inventory items render with text, images, and prices. |
| **TC_PRD_02** | Verify Image Validity | Regression | User is logged in. | 1. Inspect the source src elements of all inventory images. | Image links render corresponding high-resolution product icons. |
| **TC_PRD_03** | Sort Name: A to Z | Regression | User is logged in. | 1. Select option "Name (A to Z)" from sort dropdown. | Catalog sorting matches alphabetical order: A -> Z. |
| **TC_PRD_04** | Sort Name: Z to A | Regression | User is logged in. | 1. Select option "Name (Z to A)" from sort dropdown. | Catalog sorting matches reverse alphabetical order: Z -> A. |
| **TC_PRD_05** | Sort Price: Low to High | Regression | User is logged in. | 1. Select option "Price (low to high)" from sort dropdown. | Catalog matches sorted numerical order: cheap to expensive. |
| **TC_PRD_06** | Sort Price: High to Low | Regression | User is logged in. | 1. Select option "Price (high to low)" from sort dropdown. | Catalog matches sorted numerical order: expensive to cheap. |
| **TC_PRD_07** | Add Single Item | Smoke | User is logged in. | 1. Locate "Sauce Labs Backpack".<br>2. Click "Add to Cart". | Badge count updates to `1`. Button text changes to "Remove". |
| **TC_PRD_08** | Add Multiple Items | Sanity | User is logged in. | 1. Click "Add to Cart" on 3 separate products in succession. | Badge count increments dynamically from 1 to 2 to `3`. |
| **TC_PRD_09** | Remove Item from Catalog | Sanity | Item is added. | 1. Click "Remove" button of "Sauce Labs Backpack" on catalog page. | Badge count decrements by 1. Button reverts to "Add to Cart". |
| **TC_PRD_10** | Add Button Hover Effects | Regression | User is logged in. | 1. Hover mouse cursor over "Add to Cart" button. | Button background color shifts to indicate clickability. |

---

## 3. Product Details Module (5 Test Cases)

| Test ID | Title | Test Type | Preconditions | Steps | Expected Result |
|---|---|---|---|---|---|
| **TC_DET_01** | Open Details via Name | Smoke | User is logged in. | 1. Click the text link for "Sauce Labs Backpack". | Navigated to inventory item details page with correct product text. |
| **TC_DET_02** | Open Details via Image | Regression | User is logged in. | 1. Click the picture icon for "Sauce Labs Backpack". | Navigated to inventory item details page. |
| **TC_DET_03** | Verify Details Layout | Regression | User is on item details page. | 1. Check title, description, price, image size, and add button. | All content is fully visible, well-aligned, and matches product values. |
| **TC_DET_04** | Back to Products Navigation | Sanity | User is on item details page. | 1. Click "Back to products" link. | Returns user safely to main inventory catalog overview page. |
| **TC_DET_05** | Add/Remove on Details Page | Regression | User is on item details page. | 1. Click "Add to cart". Verify count. <br>2. Click "Remove". Verify count. | Cart badge incremented to 1, then decremented to 0 upon removal. |

---

## 4. Cart Management Module (8 Test Cases)

| Test ID | Title | Test Type | Preconditions | Steps | Expected Result |
|---|---|---|---|---|---|
| **TC_CRT_01** | Navigating to Cart | Smoke | User is logged in. | 1. Click the Shopping Cart badge icon at the top right. | Navigated to cart.html. Added products are listed correctly. |
| **TC_CRT_02** | Item Detail Sync | Regression | Product added to cart. | 1. Go to Cart page.<br>2. Cross-verify price and name against catalog. | Name and price match catalog details exactly. |
| **TC_CRT_03** | Remove Product from Cart | Smoke | Item added to cart. | 1. Go to Cart page.<br>2. Click "Remove" button next to "Sauce Labs Backpack". | Item is removed from page DOM list. Badge count updates. |
| **TC_CRT_04** | Multiple Item Removals | Sanity | 3 items added to cart. | 1. Go to Cart page.<br>2. Click "Remove" on 2 items. | Those items disappear. Cart shows remaining item. Badge is 1. |
| **TC_CRT_05** | Empty Cart State | Regression | No items in cart. | 1. Click Shopping Cart link. | Cart is empty; no products, item total, or prices display. |
| **TC_CRT_06** | Continue Shopping Navigation | Smoke | User is on Cart page. | 1. Click "Continue Shopping" button. | User redirected back to main inventory catalog overview screen. |
| **TC_CRT_07** | Checkout Navigation | Smoke | Items in cart. | 1. Click "Checkout" button. | User redirected to step 1 (checkout-step-one.html). |
| **TC_CRT_08** | Checkout Button on Empty Cart | Regression | Cart is empty. | 1. Go to Cart.<br>2. Click "Checkout" button. | Redirects to form details step (SauceDemo lets empty checkouts proceed). |

---

## 5. Checkout Information Form Module (7 Test Cases)

| Test ID | Title | Test Type | Preconditions | Steps | Expected Result |
|---|---|---|---|---|---|
| **TC_CHK_01** | Valid Form submission | Smoke | User is on Checkout Form page. | 1. Enter First Name, Last Name, and Postal Code.<br>2. Click "Continue". | Redirected to overview screen (checkout-step-two.html). |
| **TC_CHK_02** | Empty First Name Validation | Smoke | User is on Checkout Form page. | 1. Leave First Name blank.<br>2. Enter Last Name and Postal Code.<br>3. Click "Continue". | Error message displayed: "Error: First Name is required". |
| **TC_CHK_03** | Empty Last Name Validation | Smoke | User is on Checkout Form page. | 1. Enter First Name.<br>2. Leave Last Name blank.<br>3. Enter Postal Code.<br>4. Click "Continue". | Error message displayed: "Error: Last Name is required". |
| **TC_CHK_04** | Empty Postal Code Validation | Smoke | User is on Checkout Form page. | 1. Enter First Name and Last Name.<br>2. Leave Postal Code blank.<br>3. Click "Continue". | Error message displayed: "Error: Postal Code is required". |
| **TC_CHK_05** | Numeric / Text Zip Code | Regression | User is on Checkout Form page. | 1. Enter valid names.<br>2. Enter text values (e.g. `ABCDE`) in Postal Code.<br>3. Click "Continue". | Checkout form processes successfully (ReqRes accepts text/numbers). |
| **TC_CHK_06** | Cancel Checkout Step 1 | Sanity | User is on Checkout Form page. | 1. Click the "Cancel" button. | Redirected back to the cart.html page. Cart items are preserved. |
| **TC_CHK_07** | Empty Form Submission | Regression | User is on Checkout Form page. | 1. Leave all input fields blank.<br>2. Click "Continue". | Error message displayed: "Error: First Name is required". |

---

## 6. Checkout Overview Module (6 Test Cases)

| Test ID | Title | Test Type | Preconditions | Steps | Expected Result |
|---|---|---|---|---|---|
| **TC_COV_01** | Item Summary Verification | Smoke | Form step completed. | 1. Review listed items on overview page. | Names and quantity fields match items checked out. |
| **TC_COV_02** | Verify Item Subtotal Math | Smoke | Form step completed. | 1. Add price values of checkout items.<br>2. Cross-check against Item total. | Item total field matches sum of individual item prices exactly. |
| **TC_COV_03** | Verify Tax Math | Regression | Form step completed. | 1. Verify Tax calculation value matches ~8% of Item Subtotal. | Tax displays corresponding mathematical ratio. |
| **TC_COV_04** | Verify Order Total Math | Smoke | Form step completed. | 1. Add Item Subtotal and Tax.<br>2. Compare with Total value at bottom. | Total value equals Item Subtotal + Tax. |
| **TC_COV_05** | Cancel Checkout Step 2 | Sanity | User is on Overview page. | 1. Click "Cancel" button. | Redirects user back to main catalog inventory.html. Items preserved. |
| **TC_COV_06** | Finish Checkout Navigation | Smoke | User is on Overview page. | 1. Click "Finish" button. | Navigated to Checkout Complete screen (checkout-complete.html). |

---

## 7. Checkout Complete Module (2 Test Cases)

| Test ID | Title | Test Type | Preconditions | Steps | Expected Result |
|---|---|---|---|---|---|
| **TC_COM_01** | Success Screen Verification | Smoke | User finished checkout. | 1. Read header message and shipping confirmation subtitle. | Displays: "Thank you for your order!" and dispatch statements. |
| **TC_COM_02** | Back Home & Cart Clear | Smoke | User on Complete screen. | 1. Click "Back Home" button.<br>2. Inspect shopping cart badge counter. | Navigated to catalog inventory.html. Cart badge is empty (reset to 0). |

---

## 8. Session & Logout Module (3 Test Cases)

| Test ID | Title | Test Type | Preconditions | Steps | Expected Result |
|---|---|---|---|---|---|
| **TC_OUT_01** | Sidebar Logout | Smoke | User is logged in. | 1. Click burger menu button.<br>2. Click "Logout" link. | Terminated session. User is returned to Login page (index.html). |
| **TC_OUT_02** | Direct Back Block | Security | User is logged out. | 1. Click browser Back arrow key after logging out. | Page stays on login page or redirects; inventory catalog is inaccessible. |
| **TC_OUT_03** | Direct URL Ingress Block | Security | User is not logged in. | 1. Type `https://www.saucedemo.com/inventory.html` directly in browser URL bar. | Access is denied. Redirected to root login page with error text. |
