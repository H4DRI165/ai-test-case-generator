## R1: Users log in with email and password. Password must be at least 8 characters.

### R1_v1_1
Assumptions: Passwords are case-sensitive
- TC001 [Positive, High] User successfully logs in with valid email and password
  pre: User account exists with valid email and password
  steps: User visits login page / User enters valid email and password (e.g., 'validuser@example.com', 'P@ssw0rd') / User clicks on login button / User is redirected to dashboard with no errors
  expected: User is successfully logged in and redirected to the dashboard
- TC002 [Negative, High] User attempts to log in with invalid password
  pre: User account exists with valid email
  steps: User visits login page / User enters valid email and invalid password (e.g., 'validuser@example.com', 'invalidpass') / User clicks on login button / User sees error message indicating incorrect password
  expected: User sees an error message indicating incorrect password and is not logged in
- TC003 [Negative, High] User attempts to log in with password less than 8 characters
  pre: User account exists with valid email and password
  steps: User visits login page / User enters valid email and password with less than 8 characters (e.g., 'validuser@example.com', 'pass') / User clicks on login button / User sees error message indicating password length is too short
  expected: User sees an error message indicating password length is too short and is not logged in
- TC004 [Negative, Medium] User attempts to log in with invalid email and valid password
  pre: User account exists with valid password
  steps: User visits login page / User enters invalid email and valid password (e.g., 'invaliduser@example.com', 'P@ssw0rd') / User clicks on login button / User sees error message indicating invalid email
  expected: User sees an error message indicating invalid email and is not logged in
- TC005 [Negative, Medium] User attempts to log in with valid email and password of all numbers
  pre: User account exists with valid email and password
  steps: User visits login page / User enters valid email and password with all numbers (e.g., 'validuser@example.com', '12345678') / User clicks on login button / User sees error message indicating password contains only numbers
  expected: User sees an error message indicating password contains only numbers and is not logged in
- TC006 [Boundary, Low] User attempts to log in with password just below the minimum length requirement
  pre: User account exists with valid email and password
  steps: User visits login page / User enters valid email and password just below the minimum length requirement (e.g., 'validuser@example.com', 'P@ssw0rd') / User clicks on login button / User sees error message indicating password length is too short
  expected: User sees an error message indicating password length is too short and is not logged in

### R1_v1_2
Assumptions: Passwords are case-sensitive
- TC001 [Positive, High] User logs in with valid email and password that meets the minimum length requirement
  pre: System is in a state where users can log in
  steps: 1. Open the login page / 2. Enter a valid email in the email field / 3. Enter a password that meets the minimum length requirement (e.g., 'password123') in the password field / 4. Click the login button
  expected: The user is logged in and redirected to the dashboard
- TC002 [Negative, High] User attempts to log in with a password that is too short
  pre: User is on the login page
  steps: 1. Open the login page / 2. Enter a valid email in the email field / 3. Enter a password that is less than 8 characters (e.g., 'pass') in the password field / 4. Click the login button
  expected: An error message is displayed indicating the password is too short
- TC003 [Negative, High] User attempts to log in with an invalid email and valid password
  pre: User is on the login page
  steps: 1. Open the login page / 2. Enter an invalid email in the email field (e.g., 'invalidemail') / 3. Enter a valid password in the password field (e.g., 'password123') / 4. Click the login button
  expected: An error message is displayed indicating the email is invalid

### R1_v1_3
Assumptions: Users will use valid email and password combinations.
- TC001 [Positive, High] User logs in with valid email and password of at least 8 characters.
  pre: User account exists and has email and password set.
  steps: 1. Open login page. / 2. Enter valid email address. / 3. Enter valid password that is at least 8 characters long. / 4. Click 'Login' button.
  expected: User is logged in successfully.
- TC002 [Negative, High] User logs in with a valid email and a password of less than 8 characters.
  pre: User account exists and has email and password set.
  steps: 1. Open login page. / 2. Enter valid email address. / 3. Enter password of less than 8 characters. / 4. Click 'Login' button.
  expected: Login attempt fails, display error message indicating password length is insufficient.
- TC003 [Boundary, Medium] User logs in with a valid email and a password of exactly 8 characters.
  pre: User account exists and has email and password set.
  steps: 1. Open login page. / 2. Enter valid email address. / 3. Enter password of exactly 8 characters. / 4. Click 'Login' button.
  expected: User is logged in successfully.

### R1_v1_4
Assumptions: Passwords are case-sensitive. | Email format is valid (contains '@' and '.').
- TC001 [Positive, High] User logs in with a valid email and a password of exactly 8 characters.
  pre: The application is fully functional and the user has a valid account.
  steps: Open the login page. / Enter a valid email in the email field. / Enter a password of exactly 8 characters in the password field. / Click the login button. / Verify the user is logged in.
  expected: The user is successfully logged in.
- TC002 [Negative, High] User attempts to log in with a password that is less than 8 characters.
  pre: The application is fully functional and the user has a valid account.
  steps: Open the login page. / Enter a valid email in the email field. / Enter a password that is less than 8 characters in the password field. / Click the login button. / Verify that the login attempt fails and an error message is displayed.
  expected: The login attempt fails and an error message is displayed indicating the password is too short.
- TC003 [Negative, High] User attempts to log in with a password that is more than 16 characters.
  pre: The application is fully functional and the user has a valid account.
  steps: Open the login page. / Enter a valid email in the email field. / Enter a password that is more than 16 characters in the password field. / Click the login button. / Verify that the login attempt fails and an error message is displayed.
  expected: The login attempt fails and an error message is displayed indicating the password is too long.
- TC004 [Negative, Medium] User attempts to log in with an invalid password (all uppercase letters).
  pre: The application is fully functional and the user has a valid account.
  steps: Open the login page. / Enter a valid email in the email field. / Enter a password of exactly 8 characters in uppercase letters in the password field. / Click the login button. / Verify that the login attempt fails and an error message is displayed.
  expected: The login attempt fails and an error message is displayed indicating the password is incorrect.
- TC005 [Negative, Medium] User attempts to log in with a blank password.
  pre: The application is fully functional and the user has a valid account.
  steps: Open the login page. / Enter a valid email in the email field. / Click the login button. / Verify that the login attempt fails and an error message is displayed.
  expected: The login attempt fails and an error message is displayed indicating the password is required.

### R1_v1_5
Assumptions: Passwords must be alphanumeric or contain special characters.
- TC001 [Positive, High] User successfully logs in with a valid email and password that meets the length requirement.
  pre: User account exists with valid email and password.
  steps: 1. Navigate to the login page. / 2. Enter a valid email address in the email field. / 3. Enter a valid password (at least 8 characters) in the password field. / 4. Click the login button.
  expected: The user is logged in successfully and redirected to the dashboard page.
- TC002 [Negative, High] User attempts to log in with an invalid email and password that meets the length requirement.
  pre: User account exists with valid email and password.
  steps: 1. Navigate to the login page. / 2. Enter a valid email address in the email field. / 3. Enter a password (at least 8 characters) that does not match the valid password in the password field. / 4. Click the login button.
  expected: The user is not logged in and an error message indicating a failed login is displayed.
- TC003 [Boundary, Medium] User logs in with an email and password that is just within the length requirement of 8 characters.
  pre: User account exists with valid email and password.
  steps: 1. Navigate to the login page. / 2. Enter a valid email address in the email field. / 3. Enter a password (exactly 8 characters) in the password field. / 4. Click the login button.
  expected: The user is logged in successfully and redirected to the dashboard page.

### R1_v2_1
Assumptions: Passwords use only alphanumeric characters and symbols.
- TC001 [Positive, High] User logs in with a password that meets the minimum length requirement.
  pre: User has an account with a valid email and password.
  steps: User enters a valid email and a password with at least 8 characters including alphanumeric and symbols.
  expected: User is successfully logged in.
- TC002 [Negative, High] User logs in with a password that is less than 8 characters.
  pre: User has an account with a valid email and attempts to log in with a password of less than 8 characters.
  steps: User enters a valid email and a password with less than 8 characters including alphanumeric and symbols.
  expected: The system does not allow login and shows an error message indicating the password must be at least 8 characters.
- TC003 [Boundary, Medium] User logs in with a password that is exactly 8 characters.
  pre: User has an account with a valid email and attempts to log in with a password of exactly 8 characters.
  steps: User enters a valid email and a password with exactly 8 characters including alphanumeric and symbols.
  expected: User is successfully logged in.
- TC004 [Negative, Medium] User logs in with a password that is exactly 7 characters.
  pre: User has an account with a valid email and attempts to log in with a password of exactly 7 characters.
  steps: User enters a valid email and a password with exactly 7 characters including alphanumeric and symbols.
  expected: The system does not allow login and shows an error message indicating the password must be at least 8 characters.
- TC005 [Negative, Medium] User logs in with a password that is 9 characters long.
  pre: User has an account with a valid email and attempts to log in with a password of 9 characters.
  steps: User enters a valid email and a password with 9 characters including alphanumeric and symbols.
  expected: User is successfully logged in.
- TC006 [Negative, Low] User logs in with a password that is 7 characters long.
  pre: User has an account with a valid email and attempts to log in with a password of 7 characters.
  steps: User enters a valid email and a password with 7 characters including alphanumeric and symbols.
  expected: The system does not allow login and shows an error message indicating the password must be at least 8 characters.

### R1_v2_2
Assumptions: No assumptions made based on the given requirement.
- TC001 [Negative, High] Attempt to log in with a password shorter than 8 characters.
  pre: User is not logged in.
  steps: User attempts to log in with a password consisting of 7 characters. / User attempts to log in with a password consisting of 6 characters. / User attempts to log in with a password consisting of 5 characters.
  expected: The login attempt fails, showing an error message indicating that the password must be at least 8 characters long.
- TC002 [Positive, High] Attempt to log in with a valid password of exactly 8 characters.
  pre: User is not logged in.
  steps: User attempts to log in with a password consisting of 8 characters.
  expected: The login is successful and the user is authenticated.
- TC003 [Boundary, Medium] Attempt to log in with a password exactly 8 characters long, just above and just below the minimum length requirement.
  pre: User is not logged in.
  steps: User attempts to log in with a password consisting of 7 characters. / User attempts to log in with a password consisting of 9 characters.
  expected: The login attempt fails, showing an error message indicating that the password must be at least 8 characters long.

### R1_v2_3
Assumptions: Passwords are case-sensitive.
- TC001 [Positive, High] User logs in with a valid email and password that meets the minimum length requirement.
  pre: User account exists with a valid email and password that is at least 8 characters long.
  steps: User enters valid email, and password of at least 8 characters in length, logs in.
  expected: User is successfully logged in to their account.
- TC002 [Negative, High] User attempts to log in with an invalid email and password that does not meet the minimum length requirement.
  pre: User account exists with a valid email and a password that is less than 8 characters long.
  steps: User enters valid email, and password that is less than 8 characters in length, logs in.
  expected: Login fails with a message indicating the password is too short.
- TC003 [Boundary, Medium] User attempts to log in with an email and password that is exactly 8 characters long.
  pre: User account exists with a valid email and a password that is exactly 8 characters long.
  steps: User enters valid email, and password that is exactly 8 characters in length, logs in.
  expected: User is successfully logged in to their account.
- TC004 [Boundary, Medium] User attempts to log in with an email and password that is 7 characters long.
  pre: User account exists with a valid email and a password that is 7 characters long.
  steps: User enters valid email, and password that is 7 characters in length, logs in.
  expected: Login fails with a message indicating the password is too short.
- TC005 [Boundary, Medium] User attempts to log in with an email and password that is 9 characters long.
  pre: User account exists with a valid email and a password that is 9 characters long.
  steps: User enters valid email, and password that is 9 characters in length, logs in.
  expected: User is successfully logged in to their account.

### R1_v2_4
Assumptions: (none)
- TC001 [Positive, High] User logs in with a valid email and a valid password of at least 8 characters.
  pre: User account exists and has an active email and password.
  steps: Enter valid email address in the login form. / Enter password with at least 8 characters in the password field. / Click on the login button. / The system should respond with a successful login.
  expected: User is logged in successfully.
- TC002 [Negative, High] User attempts to log in with a password shorter than 8 characters.
  pre: User account exists and has an active email and password.
  steps: Enter valid email address in the login form. / Enter password with fewer than 8 characters in the password field. / Click on the login button. / The system should display an error message indicating the password length requirement.
  expected: User receives a password length error message.
- TC003 [Boundary, Medium] User attempts to log in with a password exactly 8 characters long.
  pre: User account exists and has an active email and password.
  steps: Enter valid email address in the login form. / Enter password exactly 8 characters long in the password field. / Click on the login button. / The system should respond with a successful login.
  expected: User is logged in successfully.
- TC004 [Negative, Medium] User attempts to log in with a password exactly 7 characters long.
  pre: User account exists and has an active email and password.
  steps: Enter valid email address in the login form. / Enter password exactly 7 characters long in the password field. / Click on the login button. / The system should display an error message indicating the password length requirement.
  expected: User receives a password length error message.
- TC005 [Negative, Medium] User attempts to log in with a password exactly 9 characters long.
  pre: User account exists and has an active email and password.
  steps: Enter valid email address in the login form. / Enter password exactly 9 characters long in the password field. / Click on the login button. / The system should respond with a successful login.
  expected: User is logged in successfully.

### R1_v2_5
Assumptions: Password length includes special characters, numbers, and letters.
- TC001 [Positive, High] User logs in with a password that meets the length requirement.
  pre: User has an account with a valid email address.
  steps: User enters a password of 8 characters and a valid email address.
  expected: User is successfully logged in.
- TC002 [Negative, High] User tries to log in with a password that is too short.
  pre: User has a valid email address and password length less than 8 characters.
  steps: User enters a password of 7 characters and a valid email address.
  expected: Password error message displayed, login attempt fails.
- TC003 [Boundary, Medium] User logs in with a password on the exact length limit.
  pre: User has a valid email address and password length exactly 8 characters.
  steps: User enters a password of 8 characters and a valid email address.
  expected: User is successfully logged in.
- TC004 [Boundary, Medium] User logs in with a password just below the length limit.
  pre: User has a valid email address and password length 7 characters.
  steps: User enters a password of 7 characters and a valid email address.
  expected: Password error message displayed, login attempt fails.
- TC005 [Boundary, Medium] User logs in with a password just above the length limit.
  pre: User has a valid email address and password length 9 characters.
  steps: User enters a password of 9 characters and a valid email address.
  expected: Password error message displayed, login attempt fails.

## R4: A shopper can add a product to the cart with a quantity from 1 to 10. Quantities below 1 or above 10 are rejected with an error message.

### R4_v1_1
Assumptions: The quantity must be an integer value between 1 and 10 inclusive.
- TC001 [Positive, High] Add a product with quantity 1 to the cart.
  pre: Ensure the product is available and the shopper is authenticated.
  steps: Navigate to the product page. / Click on the 'Add to Cart' button. / Enter quantity '1' in the quantity input field. / Click 'Add to Cart' button again to confirm the order.
  expected: Product added to the cart successfully with quantity 1.
- TC002 [Negative, High] Attempt to add a product with a quantity of 0 to the cart.
  pre: Ensure the product is available and the shopper is authenticated.
  steps: Navigate to the product page. / Click on the 'Add to Cart' button. / Enter quantity '0' in the quantity input field. / Click 'Add to Cart' button again to confirm the order.
  expected: Error message 'Quantity must be greater than 0' is displayed.
- TC003 [Negative, High] Attempt to add a product with a quantity of 11 to the cart.
  pre: Ensure the product is available and the shopper is authenticated.
  steps: Navigate to the product page. / Click on the 'Add to Cart' button. / Enter quantity '11' in the quantity input field. / Click 'Add to Cart' button again to confirm the order.
  expected: Error message 'Quantity must be between 1 and 10' is displayed.
- TC004 [Boundary, High] Add a product with quantity 10 to the cart.
  pre: Ensure the product is available and the shopper is authenticated.
  steps: Navigate to the product page. / Click on the 'Add to Cart' button. / Enter quantity '10' in the quantity input field. / Click 'Add to Cart' button again to confirm the order.
  expected: Product added to the cart successfully with quantity 10.

### R4_v1_2
Assumptions: No other actions affect the product's quantity when added to cart.
- TC001 [Positive, High] Add a product to the cart with a quantity of 1
  pre: User is on the product page and has a valid account.
  steps: User navigates to the product page and selects the product. / User clicks on the 'Add to Cart' button. / User selects a quantity of 1. / User clicks on the 'Add to Cart' button again to confirm the quantity selection.
  expected: The product is successfully added to the cart with a quantity of 1.
- TC002 [Positive, High] Add a product to the cart with a quantity of 5
  pre: User is on the product page and has a valid account.
  steps: User navigates to the product page and selects the product. / User clicks on the 'Add to Cart' button. / User selects a quantity of 5. / User clicks on the 'Add to Cart' button again to confirm the quantity selection.
  expected: The product is successfully added to the cart with a quantity of 5.
- TC003 [Positive, High] Add a product to the cart with a quantity of 10
  pre: User is on the product page and has a valid account.
  steps: User navigates to the product page and selects the product. / User clicks on the 'Add to Cart' button. / User selects a quantity of 10. / User clicks on the 'Add to Cart' button again to confirm the quantity selection.
  expected: The product is successfully added to the cart with a quantity of 10.
- TC004 [Negative, Medium] Attempt to add a product to the cart with a quantity less than 1
  pre: User is on the product page and has a valid account.
  steps: User navigates to the product page and selects the product. / User clicks on the 'Add to Cart' button. / User selects a quantity of 0. / User clicks on the 'Add to Cart' button again to confirm the quantity selection.
  expected: The system should reject the invalid quantity and display an error message.
- TC005 [Negative, Medium] Attempt to add a product to the cart with a quantity greater than 10
  pre: User is on the product page and has a valid account.
  steps: User navigates to the product page and selects the product. / User clicks on the 'Add to Cart' button. / User selects a quantity of 11. / User clicks on the 'Add to Cart' button again to confirm the quantity selection.
  expected: The system should reject the invalid quantity and display an error message.

### R4_v1_3
SCHEMA INVALID: test_cases[4] has invalid category 'Negative - Quantity Below 1' (allowed: Positive, Negative, Boundary). | test_cases[5] has invalid category 'Negative - Quantity Above 10' (allowed: Positive, Negative, Boundary).

### R4_v1_4
Assumptions: The shopper is authenticated and has a valid session.
- TC001 [Positive, High] Add a product with a valid quantity to the cart.
  pre: The shopper is authenticated and has a valid session.
  steps: 1. Navigate to the product details page. / 2. Click the 'Add to Cart' button. / 3. Enter a valid quantity (e.g., '3') in the quantity input field. / 4. Click the 'Add to Cart' button again to confirm the quantity.
  expected: The product is added to the cart with the specified quantity, and no error message is displayed.
- TC002 [Negative, High] Add a product with a quantity below 1.
  pre: The shopper is authenticated and has a valid session.
  steps: 1. Navigate to the product details page. / 2. Click the 'Add to Cart' button. / 3. Enter a quantity less than 1 (e.g., '0') in the quantity input field. / 4. Click the 'Add to Cart' button again to confirm the quantity.
  expected: An error message is displayed, indicating that the quantity must be at least 1.
- TC003 [Negative, High] Add a product with a quantity above 10.
  pre: The shopper is authenticated and has a valid session.
  steps: 1. Navigate to the product details page. / 2. Click the 'Add to Cart' button. / 3. Enter a quantity greater than 10 (e.g., '11') in the quantity input field. / 4. Click the 'Add to Cart' button again to confirm the quantity.
  expected: An error message is displayed, indicating that the quantity must be at most 10.
- TC004 [Boundary, Medium] Add a product with the minimum valid quantity (1).
  pre: The shopper is authenticated and has a valid session.
  steps: 1. Navigate to the product details page. / 2. Click the 'Add to Cart' button. / 3. Enter the minimum valid quantity (1) in the quantity input field. / 4. Click the 'Add to Cart' button again to confirm the quantity.
  expected: The product is added to the cart with the minimum valid quantity (1), and no error message is displayed.
- TC005 [Boundary, Medium] Add a product with the maximum valid quantity (10).
  pre: The shopper is authenticated and has a valid session.
  steps: 1. Navigate to the product details page. / 2. Click the 'Add to Cart' button. / 3. Enter the maximum valid quantity (10) in the quantity input field. / 4. Click the 'Add to Cart' button again to confirm the quantity.
  expected: The product is added to the cart with the maximum valid quantity (10), and no error message is displayed.

### R4_v1_5
Assumptions: The quantity input is validated by the server and does not allow other values than numbers
- TC001 [Positive, High] Add a product to the cart with a quantity of 1
  pre: The product is available for purchase and the shopper is logged in
  steps: Visit the product page / Add the product to the cart with a quantity of 1 / Verify that the product is added to the cart successfully / Verify that the quantity in the cart is 1
  expected: The product is added to the cart with a quantity of 1 successfully
- TC002 [Negative, High] Attempt to add a product to the cart with a quantity of 0
  pre: The product is available for purchase and the shopper is logged in
  steps: Visit the product page / Add the product to the cart with a quantity of 0
  expected: The system should display an error message indicating that the quantity must be between 1 and 10
- TC003 [Negative, High] Attempt to add a product to the cart with a quantity of 11
  pre: The product is available for purchase and the shopper is logged in
  steps: Visit the product page / Add the product to the cart with a quantity of 11
  expected: The system should display an error message indicating that the quantity must be between 1 and 10
- TC004 [Boundary, High] Add a product to the cart with a quantity of 10
  pre: The product is available for purchase and the shopper is logged in
  steps: Visit the product page / Add the product to the cart with a quantity of 10
  expected: The product is added to the cart with a quantity of 10 successfully

### R4_v2_1
Assumptions: No additional assumptions are needed for this requirement.
- TC001 [Positive, High] Add a product to the cart with a quantity of 1
  pre: The shopper is logged in and the product is in stock with a valid quantity
  steps: The shopper selects a product and clicks on the 'Add to Cart' button / The shopper enters the quantity as 1 in the input field / The shopper clicks on the 'Add to Cart' button again
  expected: The product is added to the cart successfully with a quantity of 1
- TC002 [Negative, High] Attempt to add a product to the cart with a quantity of 0
  pre: The shopper is logged in and the product is in stock with a valid quantity
  steps: The shopper selects a product and clicks on the 'Add to Cart' button / The shopper enters the quantity as 0 in the input field / The shopper clicks on the 'Add to Cart' button again
  expected: An error message is displayed indicating that the quantity must be at least 1
- TC003 [Negative, High] Attempt to add a product to the cart with a quantity of 11
  pre: The shopper is logged in and the product is in stock with a valid quantity
  steps: The shopper selects a product and clicks on the 'Add to Cart' button / The shopper enters the quantity as 11 in the input field / The shopper clicks on the 'Add to Cart' button again
  expected: An error message is displayed indicating that the quantity must be at most 10
- TC004 [Boundary, Medium] Add a product to the cart with a quantity of 1
  pre: The shopper is logged in and the product is in stock with a valid quantity
  steps: The shopper selects a product and clicks on the 'Add to Cart' button / The shopper enters the quantity as 1 in the input field / The shopper clicks on the 'Add to Cart' button again
  expected: The product is added to the cart successfully with a quantity of 1
- TC005 [Boundary, Medium] Add a product to the cart with a quantity of 9
  pre: The shopper is logged in and the product is in stock with a valid quantity
  steps: The shopper selects a product and clicks on the 'Add to Cart' button / The shopper enters the quantity as 9 in the input field / The shopper clicks on the 'Add to Cart' button again
  expected: The product is added to the cart successfully with a quantity of 9
- TC006 [Boundary, Medium] Add a product to the cart with a quantity of 10
  pre: The shopper is logged in and the product is in stock with a valid quantity
  steps: The shopper selects a product and clicks on the 'Add to Cart' button / The shopper enters the quantity as 10 in the input field / The shopper clicks on the 'Add to Cart' button again
  expected: The product is added to the cart successfully with a quantity of 10

### R4_v2_2
Assumptions: No additional assumptions
- TC001 [Negative, High] Test adding a product with a quantity of 0
  pre: A shopper is on the product details page and has a valid shopping cart.
  steps: The shopper clicks the 'Add to Cart' button and enters 0 as the quantity / The system should display an error message indicating that the quantity must be at least 1.
  expected: The system displays an error message stating 'Invalid quantity. Quantity must be at least 1.'
- TC002 [Negative, High] Test adding a product with a quantity of 11
  pre: A shopper is on the product details page and has a valid shopping cart.
  steps: The shopper clicks the 'Add to Cart' button and enters 11 as the quantity / The system should display an error message indicating that the quantity must be up to 10.
  expected: The system displays an error message stating 'Invalid quantity. Quantity must be up to 10.'
- TC003 [Positive, High] Test adding a product with a quantity of 1
  pre: A shopper is on the product details page and has a valid shopping cart.
  steps: The shopper clicks the 'Add to Cart' button and enters 1 as the quantity
  expected: The product is added to the cart successfully.
- TC004 [Positive, Medium] Test adding a product with a quantity of 5
  pre: A shopper is on the product details page and has a valid shopping cart.
  steps: The shopper clicks the 'Add to Cart' button and enters 5 as the quantity
  expected: The product is added to the cart successfully.
- TC005 [Boundary, Low] Test adding a product with a quantity of 1
  pre: A shopper is on the product details page and has a valid shopping cart.
  steps: The shopper clicks the 'Add to Cart' button and enters 1 as the quantity
  expected: The product is added to the cart successfully.
- TC006 [Boundary, Low] Test adding a product with a quantity of 10
  pre: A shopper is on the product details page and has a valid shopping cart.
  steps: The shopper clicks the 'Add to Cart' button and enters 10 as the quantity
  expected: The product is added to the cart successfully.

### R4_v2_3
Assumptions: No additional assumptions are needed for this requirement.
- TC001 [Positive, High] Add a product to the cart with a valid quantity of 1.
  pre: The product is available and the shopper has a valid session.
  steps: The shopper selects the product and enters a quantity of 1 and clicks the 'Add to Cart' button.
  expected: The product is added to the cart successfully without any error messages.
- TC002 [Negative, High] Attempt to add a product to the cart with a quantity of 0.
  pre: The product is available and the shopper has a valid session.
  steps: The shopper selects the product and enters a quantity of 0 and clicks the 'Add to Cart' button.
  expected: An error message is displayed indicating that the quantity cannot be less than 1.
- TC003 [Negative, High] Attempt to add a product to the cart with a quantity of 11.
  pre: The product is available and the shopper has a valid session.
  steps: The shopper selects the product and enters a quantity of 11 and clicks the 'Add to Cart' button.
  expected: An error message is displayed indicating that the quantity cannot exceed 10.
- TC004 [Boundary, Medium] Attempt to add a product to the cart with a quantity of 1.
  pre: The product is available and the shopper has a valid session.
  steps: The shopper selects the product and enters a quantity of 1 and clicks the 'Add to Cart' button.
  expected: The product is added to the cart successfully without any error messages.
- TC005 [Boundary, Medium] Attempt to add a product to the cart with a quantity of 10.
  pre: The product is available and the shopper has a valid session.
  steps: The shopper selects the product and enters a quantity of 10 and clicks the 'Add to Cart' button.
  expected: The product is added to the cart successfully without any error messages.
- TC006 [Boundary, Low] Attempt to add a product to the cart with a quantity of 9.
  pre: The product is available and the shopper has a valid session.
  steps: The shopper selects the product and enters a quantity of 9 and clicks the 'Add to Cart' button.
  expected: The product is added to the cart successfully without any error messages.

### R4_v2_4
Assumptions: The minimum quantity is 1 and the maximum quantity is 10 as stated in the requirement.
- TC001 [Negative, High] Add a product with a quantity less than 1 (e.g., quantity 0)
  pre: The shopper is on the product page with the product they want to add to the cart.
  steps: The shopper navigates to the product page. / The shopper enters a quantity of 0 in the cart quantity input field. / The shopper clicks the 'Add to Cart' button.
  expected: An error message is displayed indicating that the quantity cannot be less than 1.
- TC002 [Negative, High] Add a product with a quantity greater than 10 (e.g., quantity 11)
  pre: The shopper is on the product page with the product they want to add to the cart.
  steps: The shopper navigates to the product page. / The shopper enters a quantity of 11 in the cart quantity input field. / The shopper clicks the 'Add to Cart' button.
  expected: An error message is displayed indicating that the quantity cannot be greater than 10.
- TC003 [Positive, High] Add a product with a quantity of 1 (e.g., quantity 1)
  pre: The shopper is on the product page with the product they want to add to the cart.
  steps: The shopper navigates to the product page. / The shopper enters a quantity of 1 in the cart quantity input field. / The shopper clicks the 'Add to Cart' button.
  expected: The product is successfully added to the cart with a quantity of 1.
- TC004 [Positive, Medium] Add a product with a quantity of 5 (e.g., quantity 5)
  pre: The shopper is on the product page with the product they want to add to the cart.
  steps: The shopper navigates to the product page. / The shopper enters a quantity of 5 in the cart quantity input field. / The shopper clicks the 'Add to Cart' button.
  expected: The product is successfully added to the cart with a quantity of 5.
- TC005 [Boundary, Low] Add a product with the minimum quantity of 1 (e.g., quantity 1)
  pre: The shopper is on the product page with the product they want to add to the cart.
  steps: The shopper navigates to the product page. / The shopper enters a quantity of 1 in the cart quantity input field. / The shopper clicks the 'Add to Cart' button.
  expected: The product is successfully added to the cart with a quantity of 1.
- TC006 [Boundary, Low] Add a product with the maximum quantity of 10 (e.g., quantity 10)
  pre: The shopper is on the product page with the product they want to add to the cart.
  steps: The shopper navigates to the product page. / The shopper enters a quantity of 10 in the cart quantity input field. / The shopper clicks the 'Add to Cart' button.
  expected: The product is successfully added to the cart with a quantity of 10.
- TC007 [Boundary, Low] Add a product with one more than the maximum quantity (e.g., quantity 11)
  pre: The shopper is on the product page with the product they want to add to the cart.
  steps: The shopper navigates to the product page. / The shopper enters a quantity of 11 in the cart quantity input field. / The shopper clicks the 'Add to Cart' button.
  expected: An error message is displayed indicating that the quantity cannot be greater than 10.

### R4_v2_5
Assumptions: The minimum quantity is 1 and the maximum quantity is 10 as stated in the requirement.
- TC001 [Negative, High] Test adding a product with a quantity less than 1
  pre: Ensure the product is in stock and available for purchase.
  steps: Go to the product page / Click the 'Add to Cart' button / Enter a quantity less than 1 (e.g., 0) / Click 'Add to Cart'
  expected: An error message is displayed indicating the quantity must be at least 1.
- TC002 [Negative, High] Test adding a product with a quantity more than 10
  pre: Ensure the product is in stock and available for purchase.
  steps: Go to the product page / Click the 'Add to Cart' button / Enter a quantity more than 10 (e.g., 11) / Click 'Add to Cart'
  expected: An error message is displayed indicating the quantity must be at most 10.
- TC003 [Positive, Medium] Test adding a product with a valid quantity
  pre: Ensure the product is in stock and available for purchase.
  steps: Go to the product page / Click the 'Add to Cart' button / Enter a valid quantity (e.g., 5) / Click 'Add to Cart'
  expected: The product is successfully added to the cart with the specified quantity.
- TC004 [Boundary, Low] Test adding a product with the minimum quantity
  pre: Ensure the product is in stock and available for purchase.
  steps: Go to the product page / Click the 'Add to Cart' button / Enter the minimum quantity (1) / Click 'Add to Cart'
  expected: The product is successfully added to the cart with the minimum quantity of 1.
- TC005 [Boundary, Low] Test adding a product with the maximum quantity
  pre: Ensure the product is in stock and available for purchase.
  steps: Go to the product page / Click the 'Add to Cart' button / Enter the maximum quantity (10) / Click 'Add to Cart'
  expected: The product is successfully added to the cart with the maximum quantity of 10.
- TC006 [Boundary, Low] Test adding a product with a quantity exactly at the boundary
  pre: Ensure the product is in stock and available for purchase.
  steps: Go to the product page / Click the 'Add to Cart' button / Enter a quantity exactly at the boundary (e.g., 9 or 11) / Click 'Add to Cart'
  expected: The product is successfully added to the cart with the boundary quantity.
