# ShopTest Pro - Requirement Traceability Matrix (RTM)

This matrix maps functional, non-functional, API, and database system requirements to their corresponding manual and automated test cases.

| Module | Requirement ID | Requirement Description | Manual Test ID | Automated Test Function / Script |
|---|---|---|---|---|
| **Login** | **REQ_LOG_01** | Support login with valid credentials. | TC_LOG_01 | `test_login.py :: test_valid_login` |
| **Login** | **REQ_LOG_02** | Handle incorrect username input. | TC_LOG_02 | `test_login.py :: test_invalid_login_parameterized` |
| **Login** | **REQ_LOG_03** | Handle incorrect password input. | TC_LOG_03 | `test_login.py :: test_invalid_login_parameterized` |
| **Login** | **REQ_LOG_04** | Block locked out user accounts. | TC_LOG_04 | `test_login.py :: test_invalid_login_parameterized` |
| **Login** | **REQ_LOG_05** | Trigger error for empty username. | TC_LOG_05 | `test_login.py :: test_invalid_login_parameterized` |
| **Login** | **REQ_LOG_06** | Trigger error for empty password. | TC_LOG_06 | `test_login.py :: test_invalid_login_parameterized` |
| **Login** | **REQ_LOG_07** | Support performance glitch login tests. | TC_LOG_07 | `test_login.py :: test_performance_glitch_user` |
| **Login** | **REQ_LOG_08** | Mask characters inside password field. | TC_LOG_09 | Verified in POM initialization (`LoginPage`) |
| **Products** | **REQ_PRD_01** | Render list of catalog items. | TC_PRD_01 | `test_products.py :: test_verify_product_list` |
| **Products** | **REQ_PRD_02** | Verify image loading checks. | TC_PRD_02 | `test_products.py :: test_product_images` |
| **Products** | **REQ_PRD_03** | Sort catalog alphabetical A to Z. | TC_PRD_03 | `test_products.py :: test_product_sorting` |
| **Products** | **REQ_PRD_04** | Sort catalog alphabetical Z to A. | TC_PRD_04 | `test_products.py :: test_product_sorting` |
| **Products** | **REQ_PRD_05** | Sort catalog numeric Price Low-High. | TC_PRD_05 | `test_products.py :: test_product_sorting` |
| **Products** | **REQ_PRD_06** | Sort catalog numeric Price High-Low. | TC_PRD_06 | `test_products.py :: test_product_sorting` |
| **Products** | **REQ_PRD_07** | Add single inventory product to cart. | TC_PRD_07 | `test_products.py :: test_add_single_product_to_cart` |
| **Products** | **REQ_PRD_08** | Add multiple products to cart. | TC_PRD_08 | `test_products.py :: test_add_multiple_products_to_cart` |
| **Products** | **REQ_PRD_09** | Remove added product from inventory. | TC_PRD_09 | `test_products.py :: test_remove_product` |
| **Details** | **REQ_DET_01** | Open product page via name link. | TC_DET_01 | `test_products.py :: test_product_details` |
| **Details** | **REQ_DET_02** | Open product page via image click. | TC_DET_02 | `test_products.py :: test_product_details` |
| **Details** | **REQ_DET_03** | Return to catalog from detail page. | TC_DET_04 | Verified in details navigation methods |
| **Cart** | **REQ_CRT_01** | List products in cart correctly. | TC_CRT_01, 02 | `test_cart.py :: test_verify_cart` |
| **Cart** | **REQ_CRT_02** | Update cart totals on item insertions. | TC_CRT_04 | `test_cart.py :: test_update_cart` |
| **Cart** | **REQ_CRT_03** | Remove products from cart page. | TC_CRT_03 | `test_cart.py :: test_remove_product_from_cart_page` |
| **Cart** | **REQ_CRT_04** | Return to catalog from cart page. | TC_CRT_06 | `test_cart.py :: test_continue_shopping` |
| **Checkout** | **REQ_CHK_01** | Complete checkout with valid details. | TC_CHK_01 | `test_checkout.py :: test_checkout_valid_flow` |
| **Checkout** | **REQ_CHK_02** | Error for blank First Name checkout. | TC_CHK_02 | `test_checkout.py :: test_checkout_negative_validations` |
| **Checkout** | **REQ_CHK_03** | Error for blank Last Name checkout. | TC_CHK_03 | `test_checkout.py :: test_checkout_negative_validations` |
| **Checkout** | **REQ_CHK_04** | Error for blank Zip Code checkout. | TC_CHK_04 | `test_checkout.py :: test_checkout_negative_validations` |
| **Checkout** | **REQ_CHK_05** | Cancel checkout at step 1 details. | TC_CHK_06 | `test_checkout.py :: test_cancel_checkout_step_one` |
| **Overview** | **REQ_COV_01** | Verify item price calculations. | TC_COV_02 | `test_checkout.py :: test_checkout_valid_flow` |
| **Overview** | **REQ_COV_02** | Verify correct tax computations. | TC_COV_03 | `test_checkout.py :: test_checkout_valid_flow` |
| **Overview** | **REQ_COV_03** | Verify grand total (Subtotal+Tax). | TC_COV_04 | `test_checkout.py :: test_checkout_valid_flow` |
| **Overview** | **REQ_COV_04** | Cancel checkout at overview page. | TC_COV_05 | `test_checkout.py :: test_cancel_checkout_step_two` |
| **Complete** | **REQ_COM_01** | Verify success title page elements. | TC_COM_01 | `test_checkout.py :: test_checkout_valid_flow` |
| **Complete** | **REQ_COM_02** | Reset cart counter to 0 on complete. | TC_COM_02 | `test_checkout.py :: test_checkout_valid_flow` |
| **Logout** | **REQ_OUT_01** | Clear user session on logout. | TC_OUT_01 | `test_logout.py :: test_logout_successfully` |
| **Logout** | **REQ_OUT_02** | Block logged-out URLs from reloading. | TC_OUT_02, 03 | `test_logout.py :: test_logout_successfully` |
| **Database** | **REQ_DB_01** | Validate SELECT retrieving records. | TS_DB_01 | `test_database.py :: test_select_queries` |
| **Database** | **REQ_DB_02** | Validate INSERT/UPDATE/DELETE queries. | TS_DB_02 | `test_database.py :: test_insert_query`, etc. |
| **Database** | **REQ_DB_03** | Validate Primary Key violations. | TS_DB_03 | `test_database.py :: test_primary_key_constraint` |
| **Database** | **REQ_DB_04** | Validate Foreign Key constraints. | TS_DB_04 | `test_database.py :: test_foreign_key_constraint` |
| **Database** | **REQ_DB_05** | Validate NULL values constraint block. | TS_DB_05 | `test_database.py :: test_null_value_constraint` |
| **Database** | **REQ_DB_06** | Validate CHECK constraint constraints. | TS_DB_06 | `test_database.py :: test_check_constraint_negative_values` |
| **API** | **REQ_API_01** | Retrieve user listings paginated. | TS_API_01 | `test_api.py :: test_get_list_users` |
| **API** | **REQ_API_02** | Verify single user payload schema structure. | TS_API_02 | `test_api.py :: test_get_single_user_and_schema_validation` |
| **API** | **REQ_API_03** | Retrieve non-existent records returning 404. | TS_API_03 | `test_api.py :: test_get_user_not_found` |
| **API** | **REQ_API_04** | Support record creation returning 201. | TS_API_04 | `test_api.py :: test_post_create_user` |
| **API** | **REQ_API_05** | Support record modifications returning 200. | TS_API_05 | `test_api.py :: test_put_update_user` |
| **API** | **REQ_API_06** | Support record deletions returning 204. | TS_API_06 | `test_api.py :: test_delete_user` |
| **API** | **REQ_API_07** | Return valid authentication tokens. | TS_API_07 | `test_api.py :: test_auth_registration_successful` |
| **API** | **REQ_API_08** | Handle bad authentication registrations. | TS_API_08 | `test_api.py :: test_auth_registration_unsuccessful` |
