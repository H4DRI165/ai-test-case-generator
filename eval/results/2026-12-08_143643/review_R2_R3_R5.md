## R2: Users register with a username, email and password. Username must be 3 to 20 characters. Email must be a valid email address and not already registered. Password must be at least 8 characters. All three fields are required.

### R2_v1_1
Assumptions: Passwords are case sensitive. | Username can only contain letters, numbers, and underscores.
- TC001 [Positive, High] User registers with valid data
  pre: User account does not already exist
  steps: User navigates to registration page / User enters valid username (e.g., 'testuser123') / User enters valid email (e.g., 'testuser123@example.com') / User enters valid password (e.g., 'Password123!') / User submits registration form
  expected: User is registered successfully and receives a confirmation email
- TC002 [Negative, High] User attempts to register with invalid data
  pre: User account does not already exist
  steps: User navigates to registration page / User enters username with less than 3 characters (e.g., 'ab') / User enters valid email (e.g., 'testuser123@example.com') / User enters valid password (e.g., 'Password123!') / User submits registration form
  expected: User receives an error message indicating username must be at least 3 characters
- TC003 [Negative, High] User attempts to register with invalid data
  pre: User account does not already exist
  steps: User navigates to registration page / User enters username with more than 20 characters (e.g., 'usernameusernameusernameusernameusernameusernameusernameusernameusernameusernameusername') / User enters valid email (e.g., 'testuser123@example.com') / User enters valid password (e.g., 'Password123!') / User submits registration form
  expected: User receives an error message indicating username must be less than 20 characters
- TC004 [Negative, Medium] User attempts to register with invalid email
  pre: User account does not already exist
  steps: User navigates to registration page / User enters valid username (e.g., 'testuser123') / User enters invalid email (e.g., 'invalidemail.com') / User enters valid password (e.g., 'Password123!') / User submits registration form
  expected: User receives an error message indicating email is not a valid email address
- TC005 [Negative, Medium] User attempts to register with already registered email
  pre: User account does not already exist
  steps: User navigates to registration page / User enters valid username (e.g., 'testuser123') / User enters email of already registered user (e.g., 'validuser@example.com') / User enters valid password (e.g., 'Password123!') / User submits registration form
  expected: User receives an error message indicating email is already registered
- TC006 [Negative, Medium] User attempts to register with invalid email format
  pre: User account does not already exist
  steps: User navigates to registration page / User enters valid username (e.g., 'testuser123') / User enters email with no domain (e.g., 'user@example') / User enters valid password (e.g., 'Password123!') / User submits registration form
  expected: User receives an error message indicating email is not a valid email address
- TC007 [Negative, High] User attempts to register with missing email field
  pre: User account does not already exist
  steps: User navigates to registration page / User enters valid username (e.g., 'testuser123') / User enters valid password (e.g., 'Password123!') / User submits registration form
  expected: User receives an error message indicating email field is required
- TC008 [Negative, High] User attempts to register with missing username field
  pre: User account does not already exist
  steps: User navigates to registration page / User enters valid email (e.g., 'testuser123@example.com') / User enters valid password (e.g., 'Password123!') / User submits registration form
  expected: User receives an error message indicating username field is required
- TC009 [Negative, High] User attempts to register with missing password field
  pre: User account does not already exist
  steps: User navigates to registration page / User enters valid username (e.g., 'testuser123') / User enters valid email (e.g., 'testuser123@example.com') / User submits registration form
  expected: User receives an error message indicating password field is required
- TC010 [Negative, Medium] User attempts to register with invalid email format (no at symbol)
  pre: User account does not already exist
  steps: User navigates to registration page / User enters valid username (e.g., 'testuser123') / User enters email without an '@' (e.g., 'testuser123@example') / User enters valid password (e.g., 'Password123!') / User submits registration form
  expected: User receives an error message indicating email is not a valid email address
- TC011 [Negative, High] User attempts to register with special characters in username (e.g., 'user@123')
  pre: User account does not already exist
  steps: User navigates to registration page / User enters valid email (e.g., 'testuser123@example.com') / User enters valid password (e.g., 'Password123!') / User enters username with special characters (e.g., 'user@123') / User submits registration form
  expected: User receives an error message indicating username must contain only letters, numbers, and underscores
- TC012 [Negative, High] User attempts to register with special characters in password (e.g., 'Password!@#')
  pre: User account does not already exist
  steps: User navigates to registration page / User enters valid username (e.g., 'testuser123') / User enters valid email (e.g., 'testuser123@example.com') / User enters valid password with special characters (e.g., 'Password!@#') / User submits registration form
  expected: User receives an error message indicating password must be at least 8 characters

### R2_v1_2
SCHEMA INVALID: test_cases[2] has invalid category 'Negative | Boundary' (allowed: Positive, Negative, Boundary). | test_cases[6] has invalid category 'Negative | Boundary' (allowed: Positive, Negative, Boundary).

### R2_v1_3
Assumptions: Assume all email addresses are unique and valid as per email validation rules.
- TC001 [Positive, High] User registers successfully with valid username, email, and password.
  pre: User is on the registration page with all fields filled out.
  steps: User enters a valid 8-character password. / User enters a valid 3-character username. / User enters a valid email address. / User clicks the 'Register' button.
  expected: User is successfully registered and redirected to the login page.
- TC002 [Negative, High] User attempts to register with invalid or insufficient data.
  pre: User is on the registration page with partial or invalid input.
  steps: User attempts to enter a password less than 8 characters. / User attempts to enter a username less than 3 characters. / User attempts to enter an invalid email address. / User attempts to enter a duplicate email address. / User attempts to leave any required field blank.
  expected: Registration fails with appropriate error messages and input validation is performed.
- TC003 [Boundary, Medium] User attempts to register with boundary values for username length.
  pre: User is on the registration page with a boundary value for username length (e.g., 2, 21 characters).
  steps: User attempts to enter a username with 2 characters. / User attempts to enter a username with 21 characters.
  expected: Input validation fails and appropriate error messages are displayed.
- TC004 [Boundary, Medium] User attempts to register with boundary values for password length.
  pre: User is on the registration page with a boundary value for password length (e.g., 7, 9 characters).
  steps: User attempts to enter a password with 7 characters. / User attempts to enter a password with 9 characters.
  expected: Input validation fails and appropriate error messages are displayed.

### R2_v1_4
SCHEMA INVALID: test_cases[2] has invalid category 'Negative - Invalid Username' (allowed: Positive, Negative, Boundary). | test_cases[3] has invalid category 'Negative - Invalid Username' (allowed: Positive, Negative, Boundary). | test_cases[4] has invalid category 'Negative - Invalid Email' (allowed: Positive, Negative, Boundary). | test_cases[5] has invalid category 'Negative - Password Too Short' (allowed: Positive, Negative, Boundary). | test_cases[6] has invalid category 'Boundary - Empty Username' (allowed: Positive, Negative, Boundary). | test_cases[7] has invalid category 'Boundary - Empty Email' (allowed: Positive, Negative, Boundary). | test_cases[8] has invalid category 'Boundary - Empty Password' (allowed: Positive, Negative, Boundary).

### R2_v1_5
Assumptions: The email validation will not be checked against the database. | The password complexity is defined as at least 8 characters without any special characters or numbers. | Usernames and passwords are case-sensitive.
- TC001 [Positive, High] User registers with a valid username, email, and password.
  pre: User is on the registration page with all fields filled in.
  steps: User enters a valid username (e.g., 'testuser') / User enters a valid email (e.g., 'testuser@example.com') / User enters a valid password (e.g., 'Password123') / User clicks the registration button
  expected: User registration is successful with a new account created.
- TC002 [Negative, High] User attempts to register with invalid credentials.
  pre: User is on the registration page with all fields filled in.
  steps: User enters an invalid username (e.g., 'a' for less than 3 characters) / User enters a valid email (e.g., 'testuser@example.com') / User enters a valid password (e.g., 'Password123') / User clicks the registration button
  expected: Registration fails due to invalid username.
- TC003 [Negative, High] User attempts to register with invalid email.
  pre: User is on the registration page with all fields filled in.
  steps: User enters a valid username (e.g., 'testuser') / User enters an invalid email (e.g., 'testuser@exam') / User enters a valid password (e.g., 'Password123') / User clicks the registration button
  expected: Registration fails due to invalid email.
- TC004 [Negative, High] User attempts to register with an already existing email.
  pre: User is on the registration page with all fields filled in.
  steps: User enters a valid username (e.g., 'testuser') / User enters an already existing email (e.g., 'testuser@example.com') / User enters a valid password (e.g., 'Password123') / User clicks the registration button
  expected: Registration fails due to already existing email.
- TC005 [Negative, High] User attempts to register with a very short password.
  pre: User is on the registration page with all fields filled in.
  steps: User enters a valid username (e.g., 'testuser') / User enters a valid email (e.g., 'testuser@example.com') / User enters a very short password (e.g., 'Password1') / User clicks the registration button
  expected: Registration fails due to password length requirement.
- TC006 [Negative, High] User attempts to register with no username.
  pre: User is on the registration page with all fields filled in.
  steps: User enters an invalid username (e.g., '') / User enters a valid email (e.g., 'testuser@example.com') / User enters a valid password (e.g., 'Password123') / User clicks the registration button
  expected: Registration fails due to missing username field.
- TC007 [Negative, High] User attempts to register with no email.
  pre: User is on the registration page with all fields filled in.
  steps: User enters a valid username (e.g., 'testuser') / User enters an invalid email (e.g., '') / User enters a valid password (e.g., 'Password123') / User clicks the registration button
  expected: Registration fails due to missing email field.
- TC008 [Negative, High] User attempts to register with no password.
  pre: User is on the registration page with all fields filled in.
  steps: User enters a valid username (e.g., 'testuser') / User enters a valid email (e.g., 'testuser@example.com') / User enters an invalid password (e.g., '') / User clicks the registration button
  expected: Registration fails due to missing password field.

### R2_v2_1
Assumptions: Assuming no other characters are used for simplicity in character counts.
- TC001 [Positive, High] Register a user with valid credentials
  pre: User is on the registration page with valid input fields.
  steps: User enters a username of 19 characters in the username field. / User enters a valid email address in the email field. / User enters a password of 7 characters in the password field. / User clicks the 'Register' button.
  expected: User is registered successfully with the provided credentials.
- TC002 [Negative, High] Attempt to register with an invalid email address
  pre: User is on the registration page with valid input fields.
  steps: User enters a username of 19 characters in the username field. / User enters an invalid email address in the email field. / User enters a password of 7 characters in the password field. / User clicks the 'Register' button.
  expected: Registration fails with an error message indicating an invalid email address.
- TC003 [Negative, High] Attempt to register with a password shorter than 8 characters
  pre: User is on the registration page with valid input fields.
  steps: User enters a username of 19 characters in the username field. / User enters a valid email address in the email field. / User enters a password of 7 characters in the password field. / User clicks the 'Register' button.
  expected: Registration fails with an error message indicating the password is too short.
- TC004 [Negative, High] Attempt to register without a password
  pre: User is on the registration page with valid input fields.
  steps: User enters a username of 19 characters in the username field. / User enters a valid email address in the email field. / User does not enter a password in the password field. / User clicks the 'Register' button.
  expected: Registration fails with an error message indicating the password field is missing.
- TC005 [Boundary, Medium] Register with a valid username at the maximum length
  pre: User is on the registration page with valid input fields.
  steps: User enters a username of 20 characters in the username field. / User enters a valid email address in the email field. / User enters a password of 8 characters in the password field. / User clicks the 'Register' button.
  expected: User is registered successfully with the provided credentials.
- TC006 [Boundary, Medium] Attempt to register with a username one character below the maximum length
  pre: User is on the registration page with valid input fields.
  steps: User enters a username of 19 characters in the username field. / User enters a valid email address in the email field. / User enters a password of 8 characters in the password field. / User clicks the 'Register' button.
  expected: User is registered successfully with the provided credentials.
- TC007 [Boundary, Low] Attempt to register with a username one character above the maximum length
  pre: User is on the registration page with valid input fields.
  steps: User enters a username of 21 characters in the username field. / User enters a valid email address in the email field. / User enters a password of 8 characters in the password field. / User clicks the 'Register' button.
  expected: Registration fails with an error message indicating the username exceeds the maximum length.

### R2_v2_2
Assumptions: Assumption: Email validation checks include checking for a '@' symbol and a domain extension like '.com', '.org', etc.
- TC001 [Positive, High] Register a user with valid credentials.
  pre: User already registered with a different username, email, and password.
  steps: User enters a username of 'user123' (within the character limit). / User enters a valid email address 'user@example.com'. / User enters a password 'Password123'.
  expected: User account is successfully created with the provided information.
- TC002 [Negative, High] Attempt to register with invalid email format.
  pre: User already registered with a different username and password.
  steps: User enters a username of 'user123' (within the character limit). / User enters an invalid email format 'user@example' (missing '@' symbol). / User enters a password 'Password123'.
  expected: Registration fails due to invalid email format, an error message is displayed.
- TC003 [Negative, High] Attempt to register with already registered email.
  pre: User already registered with a different username and password.
  steps: User enters a username of 'user123' (within the character limit). / User enters a registered email 'user@example.com'. / User enters a password 'Password123'.
  expected: Registration fails due to email already registered, an error message is displayed.
- TC004 [Negative, Medium] Attempt to register with invalid email domain.
  pre: User already registered with a different username and password.
  steps: User enters a username of 'user123' (within the character limit). / User enters an email 'user@example' with a non-existing domain. / User enters a password 'Password123'.
  expected: Registration fails due to invalid email domain, an error message is displayed.
- TC005 [Boundary, Low] Register with minimum character limit for username.
  pre: User already registered with a different username, email, and password.
  steps: User enters a username of 'user' (minimum limit). / User enters a valid email address 'user@example.com'. / User enters a password 'Password123'.
  expected: User account is successfully created with the provided information.
- TC006 [Boundary, Low] Register with maximum character limit for username.
  pre: User already registered with a different username, email, and password.
  steps: User enters a username of 'user1234567890' (maximum limit). / User enters a valid email address 'user@example.com'. / User enters a password 'Password123'.
  expected: User account is successfully created with the provided information.
- TC007 [Boundary, Medium] Register with valid email and password, but invalid username.
  pre: User already registered with a different username, email, and password.
  steps: User enters a username of 'us' (below the minimum limit). / User enters a valid email address 'user@example.com'. / User enters a password 'Password123'.
  expected: Registration fails due to invalid username, an error message is displayed.

### R2_v2_3
Assumptions: No additional assumptions
- TC001 [Positive, High] Register with valid username, email, and password.
  pre: User is on the registration page with all required fields filled in with valid data.
  steps: Enter a username of 19 characters in the username field. / Enter a valid email address in the email field. / Enter a password of 9 characters in the password field. / Click the 'Register' button.
  expected: User is registered successfully.
- TC002 [Negative, High] Attempt to register with invalid email and valid username/password.
  pre: User is on the registration page with all required fields filled in with valid data except for the email field.
  steps: Enter a username of 19 characters in the username field. / Enter an invalid email address in the email field. / Enter a password of 9 characters in the password field. / Click the 'Register' button.
  expected: Registration fails, and an error message is displayed indicating the email is invalid.
- TC003 [Negative, High] Attempt to register with valid username/invalid email/valid password.
  pre: User is on the registration page with all required fields filled in with valid data except for the email field.
  steps: Enter a username of 19 characters in the username field. / Enter an invalid email address in the email field. / Enter a password of 9 characters in the password field. / Click the 'Register' button.
  expected: Registration fails, and an error message is displayed indicating the email is invalid.
- TC004 [Boundary, Medium] Register with the minimum length of username and password.
  pre: User is on the registration page with all required fields filled in with valid data except for the username and password fields.
  steps: Enter a username of 3 characters in the username field. / Enter a password of 8 characters in the password field. / Click the 'Register' button.
  expected: User is registered successfully.
- TC005 [Boundary, Medium] Register with the maximum length of username and password.
  pre: User is on the registration page with all required fields filled in with valid data except for the username and password fields.
  steps: Enter a username of 20 characters in the username field. / Enter a password of 20 characters in the password field. / Click the 'Register' button.
  expected: User is registered successfully.
- TC006 [Negative, High] Attempt to register with username/invalid email/valid password.
  pre: User is on the registration page with all required fields filled in with valid data except for the email field and password fields.
  steps: Enter a username of 3 characters in the username field. / Enter an invalid email address in the email field. / Enter a password of 8 characters in the password field. / Click the 'Register' button.
  expected: Registration fails, and an error message is displayed indicating the email is invalid.
- TC007 [Negative, High] Attempt to register with invalid username/valid email/valid password.
  pre: User is on the registration page with all required fields filled in with valid data except for the username field and password fields.
  steps: Enter a username of 21 characters in the username field. / Enter a valid email address in the email field. / Enter a password of 8 characters in the password field. / Click the 'Register' button.
  expected: Registration fails, and an error message is displayed indicating the username is invalid.

### R2_v2_4
SCHEMA INVALID: test_cases[1] is missing: priority. | test_cases[1] has invalid priority None (allowed: Low, Medium, High). | test_cases[2] is missing: priority. | test_cases[2] has invalid priority None (allowed: Low, Medium, High). | test_cases[3] is missing: priority. | test_cases[3] has invalid priority None (allowed: Low, Medium, High).

### R2_v2_5
Assumptions: Assuming no default email or username is already registered.
- TC001 [Positive, High] Register a user with valid 3-20 character username, valid email, and valid password.
  pre: User is on the registration page and has valid inputs for username, email, and password.
  steps: User enters a 3 character username in the username field. / User enters a valid email address in the email field. / User enters a 7 character password in the password field. / User submits the registration form.
  expected: User is registered and the form submission is successful.
- TC002 [Negative, High] Attempt to register a user with an invalid email address.
  pre: User is on the registration page and has valid inputs for username and password.
  steps: User enters a 3 character username in the username field. / User enters an invalid email address in the email field. / User enters a 7 character password in the password field. / User submits the registration form.
  expected: Registration fails and an error message is shown indicating the email is invalid.
- TC003 [Negative, High] Attempt to register a user with a username that is less than 3 characters.
  pre: User is on the registration page and has valid inputs for email and password.
  steps: User enters a 2 character username in the username field. / User enters a valid email address in the email field. / User enters a 7 character password in the password field. / User submits the registration form.
  expected: Registration fails and an error message is shown indicating the username is too short.
- TC004 [Negative, High] Attempt to register a user with a username that is more than 20 characters.
  pre: User is on the registration page and has valid inputs for email and password.
  steps: User enters a 21 character username in the username field. / User enters a valid email address in the email field. / User enters a 7 character password in the password field. / User submits the registration form.
  expected: Registration fails and an error message is shown indicating the username is too long.
- TC005 [Boundary, Medium] Register a user with a 3 character username, a valid email, and a 7 character password.
  pre: User is on the registration page and has valid inputs for email and password.
  steps: User enters a 3 character username in the username field. / User enters a valid email address in the email field. / User enters a 7 character password in the password field. / User submits the registration form.
  expected: User is registered and the form submission is successful.
- TC006 [Boundary, Medium] Register a user with a 20 character username, a valid email, and a 7 character password.
  pre: User is on the registration page and has valid inputs for email and password.
  steps: User enters a 20 character username in the username field. / User enters a valid email address in the email field. / User enters a 7 character password in the password field. / User submits the registration form.
  expected: User is registered and the form submission is successful.
- TC007 [Boundary, Low] Register a user with a 21 character username, a valid email, and a 7 character password.
  pre: User is on the registration page and has valid inputs for email and password.
  steps: User enters a 21 character username in the username field. / User enters a valid email address in the email field. / User enters a 7 character password in the password field. / User submits the registration form.
  expected: Registration fails and an error message is shown indicating the username is too long.

## R3: A user who forgot their password enters their registered email to request a reset link. The link is sent by email, is valid for 30 minutes, and can be used only once. On the reset page the user enters a new password of at least 8 characters.

### R3_v1_1
Assumptions: The user has an active account and registered email address.
- TC001 [Positive, High] User requests password reset by entering registered email
  pre: User has an active account and registered email address
  steps: Navigate to the password reset page / Enter the registered email address / Click the submit button
  expected: A password reset email is sent to the registered email address
- TC002 [Negative, High] User tries to reset password with invalid email
  pre: User has an active account but invalid email address
  steps: Navigate to the password reset page / Enter an invalid email address / Click the submit button
  expected: An error message is displayed indicating the email address is not registered
- TC003 [Boundary, Medium] User tries to reset password with registered email
  pre: User has an active account and valid email address
  steps: Navigate to the password reset page / Enter the registered email address / Click the submit button
  expected: A password reset email is sent to the registered email address
- TC004 [Positive, High] User receives password reset email and uses it successfully
  pre: User has an active account, registered email address, and a valid password reset email
  steps: Receive the password reset email / Open the email and click the password reset link / Enter a new password of at least 8 characters / Click the submit button
  expected: User is logged in with the new password
- TC005 [Negative, High] User tries to use a password reset email that has already been used
  pre: User has an active account, registered email address, and a valid password reset email that has already been used
  steps: Receive the password reset email / Open the email and click the password reset link / Enter a new password of at least 8 characters / Click the submit button
  expected: An error message is displayed indicating the email has already been used
- TC006 [Negative, High] User tries to use a password reset email after the 30 minute window
  pre: User has an active account, registered email address, and a valid password reset email that is not within the 30 minute window
  steps: Receive the password reset email / Open the email and click the password reset link / Enter a new password of at least 8 characters / Click the submit button
  expected: An error message is displayed indicating the email is expired

### R3_v1_2
Assumptions: A user exists with a registered email address. | The system can send emails successfully. | The email service supports sending links that expire within 30 minutes. | The reset password functionality is designed to prevent multiple password resets with the same email in the same 30-minute window.
- TC001 [Positive, High] User requests a password reset via email
  pre: User has registered an email address and clicks on the 'Forgot password' link.
  steps: The user enters their registered email address in the provided field. / The user clicks the 'Submit' button to request a password reset. / An email is sent to the registered email address with a password reset link. / The email contains a link that expires in 30 minutes and can be used only once. / The user clicks the reset link and is redirected to the password reset page.
  expected: The user is redirected to the password reset page where they can enter a new password.
- TC002 [Negative, Medium] User tries to reset password with an invalid email address
  pre: User does not have a registered email address and tries to request a password reset.
  steps: The user enters an invalid email address in the provided field. / The user clicks the 'Submit' button to request a password reset. / The system should not send an email and should inform the user that the email address is invalid or does not exist.
  expected: User is informed that the email address is invalid or does not exist.
- TC003 [Negative, Medium] User tries to reset password with an expired link
  pre: User receives an email with a password reset link that has expired.
  steps: The user clicks on the expired password reset link. / The system should inform the user that the link is expired and cannot be used.
  expected: User is informed that the link is expired and cannot be used.
- TC004 [Negative, Medium] User tries to reset password with an already used link
  pre: User receives an email with a password reset link that has already been used.
  steps: The user clicks on the already used password reset link. / The system should inform the user that the link has already been used and cannot be used again.
  expected: User is informed that the link has already been used and cannot be used again.
- TC005 [Boundary, Medium] User tries to reset password with a short password
  pre: User tries to reset their password with a password that is less than 8 characters.
  steps: The user enters a password that is less than 8 characters in length. / The user clicks the 'Submit' button to reset their password. / The system should inform the user that the password is too short and must be at least 8 characters long.
  expected: User is informed that the password is too short and must be at least 8 characters long.

### R3_v1_3
Assumptions: User account exists and is active.
- TC001 [Positive, High] User requests password reset using valid email address and receives a valid reset link within 30 minutes.
  pre: User has an active account and registered an email address.
  steps: User navigates to the password reset page and enters the registered email address. / User clicks the 'Send Reset Link' button. / User checks their inbox for a reset email containing a valid reset link. / User clicks the reset link in the email and is redirected to the password reset page.
  expected: User receives a valid reset link within 30 minutes and is redirected to the password reset page.
- TC002 [Negative, High] User requests password reset using an invalid email address and does not receive any response or error message.
  pre: User has an active account and registered an email address.
  steps: User navigates to the password reset page and enters a non-existent email address. / User clicks the 'Send Reset Link' button.
  expected: User does not receive any response or error message, indicating the email address is invalid.
- TC003 [Boundary, High] User requests password reset using a common email domain and receives a valid reset link within 30 minutes.
  pre: User has an active account and registered an email address from a common domain.
  steps: User navigates to the password reset page and enters a common email domain address. / User clicks the 'Send Reset Link' button.
  expected: User receives a valid reset link within 30 minutes and is redirected to the password reset page.
- TC004 [Boundary, High] User requests password reset using a non-existent email domain and receives a valid reset link within 30 minutes.
  pre: User has an active account and registered an email address from a non-existent domain.
  steps: User navigates to the password reset page and enters a non-existent email domain address. / User clicks the 'Send Reset Link' button.
  expected: User receives a valid reset link within 30 minutes and is redirected to the password reset page.
- TC005 [Negative, High] User requests password reset using an existing email address after the reset link has expired and does not receive a valid response.
  pre: User has an active account and registered an email address.
  steps: User navigates to the password reset page and enters a previously used email address from a non-existent domain. / User clicks the 'Send Reset Link' button. / User attempts to use the reset link more than 30 minutes after the initial request.
  expected: User does not receive a valid response and is not redirected to the password reset page.

### R3_v1_4
Assumptions: User has a registered email and account. User does not have a pending password reset request.
- TC001 [Positive, High] User requests a password reset via email using their registered email.
  pre: User is logged out and their account is online. User has a registered email and account. User is not part of a pending password reset request.
  steps: User navigates to the login page. / User enters their registered email. / User clicks on the 'Forgot your password?' link. / User enters their registered email again and clicks 'Submit'. / User receives an email with a password reset link.
  expected: User receives an email with a password reset link, the link is valid for 30 minutes, and can be used only once. User's account status remains unchanged.
- TC002 [Negative, High] User attempts to request a password reset with an invalid email address.
  pre: User is logged out and their account is online. User does not have a registered email and account.
  steps: User navigates to the login page. / User enters an invalid email address. / User clicks on the 'Forgot your password?' link. / User clicks 'Submit'.
  expected: User receives a message indicating that the email address entered is invalid and cannot be used for password reset.
- TC003 [Negative, High] User attempts to use an expired password reset link.
  pre: User is logged out and their account is online. User has a registered email and account. User has requested a password reset via email.
  steps: User navigates to the login page. / User enters their registered email. / User clicks on the 'Forgot your password?' link. / User enters an expired password reset link and clicks 'Submit'. / User attempts to reset their password.
  expected: User receives a message indicating that the password reset link has expired and cannot be used.
- TC004 [Negative, High] User attempts to use a reused password reset link.
  pre: User is logged out and their account is online. User has a registered email and account. User has requested a password reset via email.
  steps: User navigates to the login page. / User enters their registered email. / User clicks on the 'Forgot your password?' link. / User enters a reused password reset link and clicks 'Submit'. / User attempts to reset their password.
  expected: User receives a message indicating that the password reset link has already been used and cannot be used again.
- TC005 [Positive, High] User resets their password successfully using the password reset link.
  pre: User is logged out and their account is online. User has a registered email and account. User has requested a password reset via email.
  steps: User navigates to the login page. / User enters their registered email. / User clicks on the 'Forgot your password?' link. / User enters a valid password reset link and clicks 'Submit'. / User is redirected to the password reset page. / User enters a new password of at least 8 characters. / User clicks 'Submit' to save the new password. / User is logged in with their new password.
  expected: User's password is successfully reset and they are logged in with their new password.

### R3_v1_5
SCHEMA INVALID: test_cases[3] has invalid category 'Positive | Boundary' (allowed: Positive, Negative, Boundary).

### R3_v2_1
Assumptions: The user's email is valid and exists in the system.
- TC001 [Positive, High] User enters valid email to request a password reset.
  pre: User has a registered email on the system.
  steps: User navigates to the forgot password page. / User enters valid email (e.g., user@example.com) and clicks 'Send Reset Link'. / Email is sent to the user's registered email with a valid reset link. / User clicks the reset link to proceed.
  expected: User is redirected to the password reset page with a valid, active reset link.
- TC002 [Negative, Medium] User tries to request a password reset with an invalid email.
  pre: User has a registered email on the system.
  steps: User navigates to the forgot password page. / User enters an invalid email (e.g., invalid@example.com) and clicks 'Send Reset Link'. / No email is sent and the user is informed of the invalid email.
  expected: User is informed of the invalid email and the forgot password page does not proceed.
- TC003 [Boundary, Low] User tries to request a password reset with an email at the maximum limit of characters.
  pre: User has a registered email on the system.
  steps: User navigates to the forgot password page. / User enters email (e.g., user@exa.mp_le.com) with 68 characters and clicks 'Send Reset Link'. / Email is sent to the user's registered email with a valid reset link.
  expected: User receives an email with a valid, active reset link.
- TC004 [Boundary, Low] User tries to request a password reset with an email at the minimum limit of characters.
  pre: User has a registered email on the system.
  steps: User navigates to the forgot password page. / User enters email (e.g., user@example.com) with 8 characters and clicks 'Send Reset Link'. / Email is sent to the user's registered email with a valid reset link.
  expected: User receives an email with a valid, active reset link.
- TC005 [Negative, Low] User tries to request a password reset with an email within the valid range but the system is temporarily unavailable.
  pre: User has a registered email on the system.
  steps: User navigates to the forgot password page. / User enters email (e.g., user@example.com) and clicks 'Send Reset Link'. / The system returns an error message indicating temporary unavailability.
  expected: User is informed of the system's temporary unavailability.
- TC006 [Negative, Medium] User tries to use the reset link after 30 minutes of expiration.
  pre: User has a valid reset link with 30 minutes validity.
  steps: User navigates to the password reset page using a valid reset link. / User enters a new password (e.g., password) and clicks 'Submit'. / The system rejects the new password as it is too short.
  expected: User is informed that the new password must be at least 8 characters.
- TC007 [Positive, High] User successfully resets their password with a valid and minimum 8 character new password.
  pre: User has a valid reset link and a minimum 8 character new password.
  steps: User navigates to the password reset page using a valid reset link. / User enters a new password (e.g., strongpassword123) and clicks 'Submit'. / Password reset is successful and the user is redirected to the login page.
  expected: User is successfully logged in with their new password.

### R3_v2_2
Assumptions: User can enter a valid email address. | User has a registered email address. | User's password reset request has not expired.
- TC001 [Positive, High] User requests a password reset with a valid email and enters a new password of at least 8 characters.
  pre: User has a registered email address.
  steps: User enters valid email address in the password reset request form. / User enters a new password of at least 8 characters in the password field. / User clicks the 'Send Reset Link' button.
  expected: Password reset link is sent to the user's email, new password is successfully set, and user is redirected to the login page.
- TC002 [Negative, High] User requests a password reset with a non-existent email.
  pre: User attempts to send a password reset request with a non-existent email.
  steps: User enters a non-existent email address in the password reset request form. / User clicks the 'Send Reset Link' button.
  expected: The system should display an error message indicating that the email address is invalid or does not exist.
- TC003 [Negative, High] User requests a password reset with an existing email but enters a new password less than 8 characters.
  pre: User has a registered email address and requests a password reset, but enters a new password less than 8 characters.
  steps: User enters a valid email address in the password reset request form. / User enters a new password less than 8 characters in the password field. / User clicks the 'Send Reset Link' button.
  expected: The system should display an error message indicating that the new password must be at least 8 characters long.
- TC004 [Boundary, Medium] User requests a password reset with an existing email and enters a new password that is exactly 8 characters.
  pre: User has a registered email address and requests a password reset, but enters a new password exactly 8 characters.
  steps: User enters a valid email address in the password reset request form. / User enters a new password exactly 8 characters in the password field. / User clicks the 'Send Reset Link' button.
  expected: Password reset link is sent to the user's email, new password is successfully set, and user is redirected to the login page.
- TC005 [Boundary, Medium] User requests a password reset with an existing email and enters a new password that is one character more than 8 characters.
  pre: User has a registered email address and requests a password reset, but enters a new password exactly 9 characters.
  steps: User enters a valid email address in the password reset request form. / User enters a new password exactly 9 characters in the password field. / User clicks the 'Send Reset Link' button.
  expected: The system should display an error message indicating that the new password must be at least 8 characters long.
- TC006 [Boundary, Medium] User requests a password reset with an existing email and enters a new password that is one character less than 8 characters.
  pre: User has a registered email address and requests a password reset, but enters a new password exactly 7 characters.
  steps: User enters a valid email address in the password reset request form. / User enters a new password exactly 7 characters in the password field. / User clicks the 'Send Reset Link' button.
  expected: Password reset link is sent to the user's email, new password is successfully set, and user is redirected to the login page.

### R3_v2_3
Assumptions: No additional assumptions provided based on the given requirement.
- TC001 [Positive, High] User enters valid email and receives a password reset link within 30 minutes.
  pre: User has registered with valid email and registered successfully.
  steps: User enters valid email address in the 'Email' field. / User clicks the 'Send Reset Link' button.
  expected: User receives a password reset email with a valid link within 30 minutes.
- TC002 [Negative, Medium] User enters invalid email and receives an error message.
  pre: User has registered with valid email and registered successfully.
  steps: User enters a non-existent email address in the 'Email' field. / User clicks the 'Send Reset Link' button.
  expected: User receives an error message indicating the email is not registered.
- TC003 [Boundary, Medium] User enters a valid email and receives a password reset link at the exact expiration time of 30 minutes.
  pre: User has registered with valid email and registered successfully.
  steps: User enters valid email address in the 'Email' field. / User clicks the 'Send Reset Link' button.
  expected: User receives a password reset email with a link that is exactly 30 minutes old.
- TC004 [Negative, Low] User enters a valid email and receives no password reset link within the 30-minute window.
  pre: User has registered with valid email and registered successfully.
  steps: User enters valid email address in the 'Email' field. / User clicks the 'Send Reset Link' button.
  expected: User receives no password reset link because the system did not send one within the 30-minute window.
- TC005 [Positive, Low] User enters a valid email and receives a password reset link at the beginning of the 30-minute window.
  pre: User has registered with valid email and registered successfully.
  steps: User enters valid email address in the 'Email' field. / User clicks the 'Send Reset Link' button.
  expected: User receives a password reset email with a link that is exactly 1 minute old.
- TC006 [Negative, Low] User enters a valid email and receives a password reset link that is 31 minutes old.
  pre: User has registered with valid email and registered successfully.
  steps: User enters valid email address in the 'Email' field. / User clicks the 'Send Reset Link' button.
  expected: User receives an error message indicating the link is no longer valid.

### R3_v2_4
Assumptions: User has a registered email address. | User's email has not been used to request a password reset within the last 30 minutes.
- TC001 [Positive, High] User requests a password reset using a valid email.
  pre: User is logged out and on the login page.
  steps: Enter the user's registered email and click the 'Forgot password?' link. / Open the email sent by the system and click the password reset link. / On the reset page, enter a new password of 9 characters and click 'Reset password'.
  expected: The user's password is successfully reset, and they are redirected to the login page.
- TC002 [Negative, Medium] User tries to request a password reset with an invalid email.
  pre: User is logged out and on the login page.
  steps: Enter a non-existent email address and click the 'Forgot password?' link.
  expected: The system displays an error message indicating the email is invalid and the user may need to enter a valid email.
- TC003 [Boundary, Low] User requests a password reset using the minimum allowed email length.
  pre: User is logged out and on the login page.
  steps: Enter the minimum allowed email length (8 characters) and click the 'Forgot password?' link.
  expected: The system processes the request as a valid email and sends the password reset email.
- TC004 [Boundary, Low] User requests a password reset using an email length just below the limit.
  pre: User is logged out and on the login page.
  steps: Enter the maximum allowed email length - 1 character (7 characters) and click the 'Forgot password?' link.
  expected: The system processes the request as a valid email and sends the password reset email.
- TC005 [Boundary, Low] User requests a password reset using the maximum allowed email length.
  pre: User is logged out and on the login page.
  steps: Enter the maximum allowed email length (30 characters) and click the 'Forgot password?' link.
  expected: The system processes the request as a valid email and sends the password reset email.
- TC006 [Negative, Medium] User tries to use an already used email to request a password reset.
  pre: User is logged out and on the login page.
  steps: Enter the user's registered email and click the 'Forgot password?' link. / Open the email sent by the system and click the password reset link. / On the reset page, enter a new password of 9 characters and click 'Reset password'. / Attempt to reset the password using the same email and new password.
  expected: The system displays an error message indicating the email has already been used to request a password reset.

### R3_v2_5
Assumptions: Email is a valid email address format
- TC001 [Positive, High] User requests a password reset link successfully with a valid email
  pre: User has registered an email address with the system
  steps: User navigates to the password reset page / User enters a valid email address / User clicks the submit button
  expected: A password reset link is sent to the provided email address
- TC002 [Negative, High] User attempts to request a password reset link with an invalid email
  pre: User has registered an email address with the system
  steps: User navigates to the password reset page / User enters an invalid email address (e.g., 12345@invalid.com) / User clicks the submit button
  expected: An error message is displayed indicating the email address is invalid
- TC003 [Boundary, Medium] User requests a password reset link with an email at the limit of 50 characters
  pre: User has registered an email address with the system
  steps: User navigates to the password reset page / User enters an email address with exactly 50 characters / User clicks the submit button
  expected: A password reset link is sent to the provided email address
- TC004 [Boundary, Medium] User requests a password reset link with an email just below the 50 character limit (49 characters)
  pre: User has registered an email address with the system
  steps: User navigates to the password reset page / User enters an email address with exactly 49 characters / User clicks the submit button
  expected: A password reset link is sent to the provided email address
- TC005 [Boundary, Medium] User requests a password reset link with an email just above the 50 character limit (51 characters)
  pre: User has registered an email address with the system
  steps: User navigates to the password reset page / User enters an email address with exactly 51 characters / User clicks the submit button
  expected: An error message is displayed indicating the email address is invalid
- TC006 [Negative, High] User attempts to request a password reset link with an email address that does not exist
  pre: User has registered an email address with the system
  steps: User navigates to the password reset page / User enters an email address that does not exist (e.g., invalidemail@invalid.com) / User clicks the submit button
  expected: An error message is displayed indicating the email address is invalid
- TC007 [Positive, High] User successfully resets their password with a valid new password
  pre: User has received a password reset link via email and clicked on the link
  steps: User navigates to the password reset page / User enters a new password that meets the requirements (e.g., 8 characters or more) / User clicks the submit button
  expected: The user's password is successfully updated

## R5: The system should let users upload a profile picture.

### R5_v1_1
Assumptions: Users are authenticated before uploading a profile picture.
- TC001 [Positive, High] User uploads a valid image file (JPEG, PNG) with a size up to 2MB
  pre: User is logged in and has a profile that supports uploading a profile picture.
  steps: User navigates to the profile settings page. / User selects the 'Upload Profile Picture' button. / User chooses a JPEG or PNG image file from their device. / User selects the image and clicks 'Upload'.
  expected: The profile picture is successfully uploaded and displayed on the profile settings page.
- TC002 [Negative, High] User attempts to upload an invalid image file (e.g., PDF, DOCX) with a size up to 2MB
  pre: User is logged in and has a profile that supports uploading a profile picture.
  steps: User navigates to the profile settings page. / User selects the 'Upload Profile Picture' button. / User chooses a PDF or DOCX file from their device. / User selects the file and clicks 'Upload'.
  expected: An error message is displayed indicating that the file type is not allowed.
- TC003 [Negative, High] User attempts to upload an image file larger than 2MB
  pre: User is logged in and has a profile that supports uploading a profile picture.
  steps: User navigates to the profile settings page. / User selects the 'Upload Profile Picture' button. / User chooses a JPEG or PNG image file from their device that is larger than 2MB. / User selects the file and clicks 'Upload'.
  expected: An error message is displayed indicating that the file size is too large.
- TC004 [Negative, Medium] User attempts to upload an image file that is not supported (e.g., GIF)
  pre: User is logged in and has a profile that supports uploading a profile picture.
  steps: User navigates to the profile settings page. / User selects the 'Upload Profile Picture' button. / User chooses a GIF file from their device. / User selects the file and clicks 'Upload'.
  expected: An error message is displayed indicating that the file type is not allowed.
- TC005 [Boundary, Low] User attempts to upload a profile picture with a size exactly at 2MB
  pre: User is logged in and has a profile that supports uploading a profile picture.
  steps: User navigates to the profile settings page. / User selects the 'Upload Profile Picture' button. / User chooses a JPEG or PNG image file from their device that is exactly 2MB in size. / User selects the file and clicks 'Upload'.
  expected: The profile picture is successfully uploaded and displayed on the profile settings page.

### R5_v1_2
Assumptions: Users can navigate to the profile section without any issues.
- TC001 [Positive, High] User uploads a valid image file type
  pre: User is logged in and on the profile section.
  steps: User clicks on the profile picture upload button. / User selects a valid image file (e.g., .jpg, .png) from their device. / User clicks on the 'Upload' button. / User sees a confirmation message indicating the image was successfully uploaded.
  expected: The profile picture is uploaded successfully and the user is redirected to the profile page with the new image.
- TC002 [Negative, Medium] User attempts to upload an invalid image file type
  pre: User is logged in and on the profile section.
  steps: User clicks on the profile picture upload button. / User selects an invalid image file (e.g., a text document) from their device. / User clicks on the 'Upload' button. / User sees an error message indicating the file type is not allowed.
  expected: An error message is displayed, and the user is informed that the file type is not allowed.
- TC003 [Boundary, Medium] User attempts to upload a very large file
  pre: User is logged in and on the profile section.
  steps: User clicks on the profile picture upload button. / User selects a very large image file (e.g., 10MB) from their device. / User clicks on the 'Upload' button. / User sees an error message indicating the file size exceeds the allowed limit.
  expected: An error message is displayed, and the user is informed that the file size exceeds the allowed limit.

### R5_v1_3
Assumptions: Users can navigate to the profile settings page. | The system has a profile settings form with a file input for uploading a profile picture.
- TC001 [Positive, High] User successfully uploads a valid image file
  pre: User is logged in and navigates to the profile settings page.
  steps: User opens the profile settings page. / User selects the file input field for uploading a profile picture. / User chooses a valid image file (e.g., jpg, png) from their device. / User clicks the submit button. / User verifies that the profile picture is updated on the profile settings page.
  expected: The profile picture is successfully updated and displayed on the profile settings page.
- TC002 [Negative, High] User attempts to upload an invalid image file
  pre: User is logged in and navigates to the profile settings page.
  steps: User opens the profile settings page. / User selects the file input field for uploading a profile picture. / User chooses a file that does not match any valid image format (e.g., .txt file). / User clicks the submit button. / User verifies that a validation error message is displayed indicating the file type is invalid.
  expected: A validation error message is displayed indicating the file type is invalid.
- TC003 [Boundary, Medium] User attempts to upload a file larger than the allowed size limit
  pre: User is logged in and navigates to the profile settings page.
  steps: User opens the profile settings page. / User selects the file input field for uploading a profile picture. / User chooses a file that exceeds the allowed maximum size limit (e.g., a 50MB image file). / User clicks the submit button. / User verifies that a file size limit error message is displayed.
  expected: A file size limit error message is displayed indicating the file exceeds the allowed maximum size limit.

### R5_v1_4
Assumptions: Users are authenticated and have a valid account to upload a profile picture.
- TC001 [Positive, High] User successfully uploads a profile picture with a valid file type and size.
  pre: User is logged in and has a valid account.
  steps: Log in to the system as a user. / Navigate to the profile settings page. / Select a valid image file (e.g., JPEG, PNG) from the device. / Upload the image and confirm the upload by pressing the save or apply button. / Check if the uploaded image appears on the profile page.
  expected: The profile picture is successfully uploaded and displayed on the user's profile page.
- TC002 [Negative, High] User attempts to upload an invalid file type or size, resulting in an error.
  pre: User is logged in and has a valid account.
  steps: Log in to the system as a user. / Navigate to the profile settings page. / Select an invalid image file (e.g., a zip file) from the device. / Attempt to upload the invalid file and observe any error messages displayed.
  expected: An error message is displayed indicating the file type or size is invalid.
- TC003 [Boundary, Medium] User attempts to upload a file within the file size limit, resulting in a successful upload.
  pre: User is logged in and has a valid account.
  steps: Log in to the system as a user. / Navigate to the profile settings page. / Select an image file that is close to the maximum allowed size. / Attempt to upload the file and observe if the upload is successful and the file appears on the profile page.
  expected: The file is successfully uploaded and appears on the user's profile page.
- TC004 [Boundary, Medium] User attempts to upload a file beyond the file size limit, resulting in a failure.
  pre: User is logged in and has a valid account.
  steps: Log in to the system as a user. / Navigate to the profile settings page. / Select an image file that is significantly larger than the maximum allowed size. / Attempt to upload the file and observe any error messages displayed.
  expected: An error message is displayed indicating the file size exceeds the limit.

### R5_v1_5
Assumptions: Users can use any common image format (e.g., JPEG, PNG) and the system should support standard resolutions and sizes.
- TC001 [Positive, High] User uploads a valid profile picture
  pre: User is logged in and has a valid account
  steps: User navigates to the profile settings page / User selects the 'Upload Profile Picture' option / User selects a valid profile picture from their device (e.g., JPEG, PNG format, standard resolution and size) / User clicks the 'Upload' button / User is redirected to the profile settings page with the uploaded profile picture displayed
  expected: The uploaded profile picture is displayed on the profile settings page, and the user's account is updated with the new picture.
- TC002 [Negative, High] User attempts to upload an invalid profile picture
  pre: User is logged in and has a valid account
  steps: User navigates to the profile settings page / User selects the 'Upload Profile Picture' option / User attempts to select a file that does not exist on their device (e.g., a non-existing file path or a file with an unsupported format) / User clicks the 'Upload' button / User is prompted with an error message indicating that the file is invalid or cannot be uploaded
  expected: An error message is displayed indicating that the file is invalid or cannot be uploaded.
- TC003 [Boundary, Medium] User uploads a profile picture with standard resolution and size
  pre: User is logged in and has a valid account
  steps: User navigates to the profile settings page / User selects the 'Upload Profile Picture' option / User selects a standard resolution and size profile picture (e.g., 500x500 pixels, 2MB in size) / User clicks the 'Upload' button / User is redirected to the profile settings page with the uploaded standard resolution and size profile picture displayed
  expected: The uploaded standard resolution and size profile picture is displayed on the profile settings page, and the user's account is updated with the new picture.

### R5_v2_1
Assumptions: Users can only upload one profile picture at a time.
- TC001 [Positive, High] User uploads a valid image file with a size below the system limit.
  pre: User is logged in and has an account.
  steps: User navigates to the profile picture upload page. / User selects and uploads an image file with a size less than the system limit. / User clicks the 'Save' or 'Upload' button.
  expected: The profile picture is successfully uploaded and displayed on the user profile page.
- TC002 [Negative, High] User attempts to upload an image file with a size above the system limit.
  pre: User is logged in and has an account.
  steps: User navigates to the profile picture upload page. / User selects and uploads an image file with a size exceeding the system limit. / User clicks the 'Save' or 'Upload' button.
  expected: The system rejects the upload and displays an error message indicating the file size limit has been exceeded.
- TC003 [Boundary, Medium] User attempts to upload a profile picture with the maximum allowed size.
  pre: User is logged in and has an account.
  steps: User navigates to the profile picture upload page. / User selects and uploads the maximum allowed image file size. / User clicks the 'Save' or 'Upload' button.
  expected: The profile picture is successfully uploaded and displayed on the user profile page.
- TC004 [Boundary, Medium] User attempts to upload a profile picture with the minimum allowed size.
  pre: User is logged in and has an account.
  steps: User navigates to the profile picture upload page. / User selects and uploads the minimum allowed image file size. / User clicks the 'Save' or 'Upload' button.
  expected: The profile picture is successfully uploaded and displayed on the user profile page.
- TC005 [Negative, Medium] User attempts to upload a profile picture with a non-image file type.
  pre: User is logged in and has an account.
  steps: User navigates to the profile picture upload page. / User selects and uploads a non-image file type such as a PDF or Word document. / User clicks the 'Save' or 'Upload' button.
  expected: The system rejects the upload and displays an error message indicating the file type is not allowed.
- TC006 [Negative, Low] User attempts to upload a profile picture with a name above the system limit.
  pre: User is logged in and has an account.
  steps: User navigates to the profile picture upload page. / User selects and uploads a file named 'a'. / User clicks the 'Save' or 'Upload' button.
  expected: The system rejects the upload and displays an error message indicating the file name exceeds the system limit.

### R5_v2_2
Assumptions: Users must be able to upload a profile picture without any additional file types, sizes, or formats restrictions.
- TC001 [Positive, High] User uploads a profile picture with a file size of up to 2MB.
  pre: User is logged in and has a valid account.
  steps: User selects a JPG image file from their device, ensuring its file size does not exceed 2MB, and uploads it through the profile picture upload form. / User's profile picture is updated with the selected file.
  expected: User's profile picture is successfully updated with the selected JPG image file without any errors or issues.
- TC002 [Negative, High] User tries to upload a profile picture with a file size exceeding 2MB.
  pre: User is logged in and has a valid account.
  steps: User selects a JPG image file from their device, ensuring its file size exceeds 2MB, and uploads it through the profile picture upload form.
  expected: User is prompted to upload a file that is not larger than 2MB, an error message is displayed, and the uploaded file is not saved to their profile picture.
- TC003 [Boundary, Medium] User attempts to upload a profile picture with a file size exactly at 2MB.
  pre: User is logged in and has a valid account.
  steps: User selects a JPG image file from their device, ensuring its file size is exactly 2MB, and uploads it through the profile picture upload form.
  expected: User's profile picture is successfully updated with the selected JPG image file without any errors or issues.
- TC004 [Negative, Medium] User tries to upload a profile picture with a file size slightly less than 2MB.
  pre: User is logged in and has a valid account.
  steps: User selects a JPG image file from their device, ensuring its file size is just under 2MB, and uploads it through the profile picture upload form.
  expected: User is prompted to upload a file that is not larger than 2MB, an error message is displayed, and the uploaded file is not saved to their profile picture.
- TC005 [Boundary, Medium] User attempts to upload a profile picture with a file size slightly more than 2MB.
  pre: User is logged in and has a valid account.
  steps: User selects a JPG image file from their device, ensuring its file size is just over 2MB, and uploads it through the profile picture upload form.
  expected: User is prompted to upload a file that is not larger than 2MB, an error message is displayed, and the uploaded file is not saved to their profile picture.
- TC006 [Negative, Low] User tries to upload a profile picture with a file type other than JPG.
  pre: User is logged in and has a valid account.
  steps: User selects a PNG image file from their device, uploads it through the profile picture upload form.
  expected: User is prompted to upload a JPG image file, an error message is displayed, and the uploaded file is not saved to their profile picture.

### R5_v2_3
Assumptions: No limits are stated for file size or file type.
- TC001 [Positive, High] User uploads a valid profile picture (e.g., image/jpeg).
  pre: User is logged in and has permissions to upload a profile picture.
  steps: User navigates to the profile settings page. / User selects a valid image file (e.g., image/jpeg) from their device. / User clicks the 'Upload Profile Picture' button. / User's profile picture is successfully updated.
  expected: User's profile picture is updated successfully.
- TC002 [Negative, High] User attempts to upload an invalid file type (e.g., text/plain).
  pre: User is logged in and has permissions to upload a profile picture.
  steps: User navigates to the profile settings page. / User selects a file with an invalid type (e.g., text/plain) from their device. / User clicks the 'Upload Profile Picture' button. / User is informed that the uploaded file type is not allowed.
  expected: User is informed that the uploaded file type is not allowed.
- TC003 [Negative, High] User attempts to upload an invalid file size (e.g., over 5MB).
  pre: User is logged in and has permissions to upload a profile picture.
  steps: User navigates to the profile settings page. / User selects a file with a large size (over 5MB) from their device. / User clicks the 'Upload Profile Picture' button. / User is informed that the file size exceeds the allowed limit.
  expected: User is informed that the file size exceeds the allowed limit.
- TC004 [Boundary, Low] User uploads a profile picture exactly at the size limit (e.g., 5MB).
  pre: User is logged in and has permissions to upload a profile picture.
  steps: User navigates to the profile settings page. / User selects a file with a size of 5MB from their device. / User clicks the 'Upload Profile Picture' button. / User's profile picture is successfully updated.
  expected: User's profile picture is updated successfully.
- TC005 [Boundary, Low] User attempts to upload a profile picture smaller than the limit (e.g., 4.5MB).
  pre: User is logged in and has permissions to upload a profile picture.
  steps: User navigates to the profile settings page. / User selects a file with a size of 4.5MB from their device. / User clicks the 'Upload Profile Picture' button. / User's profile picture is successfully updated.
  expected: User's profile picture is successfully updated.
- TC006 [Boundary, Low] User attempts to upload a profile picture larger than the limit (e.g., 5.5MB).
  pre: User is logged in and has permissions to upload a profile picture.
  steps: User navigates to the profile settings page. / User selects a file with a size of 5.5MB from their device. / User clicks the 'Upload Profile Picture' button. / User is informed that the file size exceeds the allowed limit.
  expected: User is informed that the file size exceeds the allowed limit.

### R5_v2_4
Assumptions: Users can upload images with a maximum size of 2MB and a minimum size of 1KB.
- TC001 [Positive, High] Upload a profile picture with a size of 1KB.
  pre: User is logged in and has a profile that requires a profile picture.
  steps: User uploads a profile picture with a size of 1KB. / Verify the profile picture appears on the user's profile page.
  expected: The profile picture is successfully uploaded and visible on the user's profile page.
- TC002 [Negative, High] Attempt to upload a profile picture that is smaller than 1KB.
  pre: User is logged in and has a profile that requires a profile picture.
  steps: User attempts to upload a profile picture that is smaller than 1KB. / Attempt to upload a picture with a size of 100 bytes.
  expected: The upload fails and an error message is displayed, indicating the required minimum size of the profile picture is 1KB.
- TC003 [Positive, High] Upload a profile picture with a size of 2MB.
  pre: User is logged in and has a profile that requires a profile picture.
  steps: User uploads a profile picture with a size of 2MB. / Verify the profile picture appears on the user's profile page.
  expected: The profile picture is successfully uploaded and visible on the user's profile page.
- TC004 [Boundary, Medium] Attempt to upload a profile picture with a size of 1.5MB.
  pre: User is logged in and has a profile that requires a profile picture.
  steps: User attempts to upload a profile picture with a size of 1.5MB. / Attempt to upload a picture with a size of 1.5MB.
  expected: The upload is successful and the profile picture appears on the user's profile page.
- TC005 [Boundary, Medium] Attempt to upload a profile picture with a size of 0.5MB.
  pre: User is logged in and has a profile that requires a profile picture.
  steps: User attempts to upload a profile picture with a size of 0.5MB. / Attempt to upload a picture with a size of 0.5MB.
  expected: The upload is successful and the profile picture appears on the user's profile page.
- TC006 [Negative, High] Attempt to upload a profile picture that is larger than 2MB.
  pre: User is logged in and has a profile that requires a profile picture.
  steps: User attempts to upload a profile picture that is larger than 2MB. / Attempt to upload a picture with a size of 2.5MB.
  expected: The upload fails and an error message is displayed, indicating the maximum size for a profile picture is 2MB.

### R5_v2_5
Assumptions: Users can upload images of various formats and sizes.
- TC001 [Positive, High] Upload a valid image file (JPEG format).
  pre: User is logged in and has a profile.
  steps: User navigates to the profile settings page. / User selects the 'Upload Profile Picture' button. / User chooses a valid JPEG image file (e.g., 'image.jpg') from their device. / User clicks 'Upload' or 'Save' button. / User verifies the image is displayed on the profile page.
  expected: The profile picture is uploaded successfully and displayed on the profile page.
- TC002 [Negative, High] Attempt to upload a non-image file (PDF file).
  pre: User is logged in and has a profile.
  steps: User navigates to the profile settings page. / User selects the 'Upload Profile Picture' button. / User chooses a PDF file from their device. / User attempts to upload the file. / User verifies the error message indicating the file type is not allowed.
  expected: The system displays an error message indicating the uploaded file is not an image.
- TC003 [Negative, High] Attempt to upload a large image file (2 MB).
  pre: User is logged in and has a profile.
  steps: User navigates to the profile settings page. / User selects the 'Upload Profile Picture' button. / User chooses a JPEG image file larger than 2 MB. / User attempts to upload the file. / User verifies the error message indicating the file size is too large.
  expected: The system displays an error message indicating the uploaded file exceeds the maximum size limit.
- TC004 [Negative, Medium] Attempt to upload a file with a restricted file extension (PNG).
  pre: User is logged in and has a profile.
  steps: User navigates to the profile settings page. / User selects the 'Upload Profile Picture' button. / User chooses a PNG image file from their device. / User attempts to upload the file. / User verifies the error message indicating the file type is not allowed.
  expected: The system displays an error message indicating the uploaded file is not an image.
- TC005 [Boundary, Medium] Attempt to upload a file exactly at the 2 MB limit (2048 KB).
  pre: User is logged in and has a profile.
  steps: User navigates to the profile settings page. / User selects the 'Upload Profile Picture' button. / User chooses a JPEG image file exactly 2 MB in size. / User attempts to upload the file. / User verifies the error message indicating the file size is too large.
  expected: The system displays an error message indicating the uploaded file exceeds the maximum size limit.
- TC006 [Boundary, Medium] Attempt to upload a file just below the 2 MB limit (1999 KB).
  pre: User is logged in and has a profile.
  steps: User navigates to the profile settings page. / User selects the 'Upload Profile Picture' button. / User chooses a JPEG image file just below 2 MB in size. / User attempts to upload the file. / User verifies the image is uploaded successfully and displayed on the profile page.
  expected: The profile picture is uploaded successfully and displayed on the profile page.
- TC007 [Boundary, Low] Attempt to upload a file just above the 2 MB limit (2049 KB).
  pre: User is logged in and has a profile.
  steps: User navigates to the profile settings page. / User selects the 'Upload Profile Picture' button. / User chooses a JPEG image file just above 2 MB in size. / User attempts to upload the file. / User verifies the error message indicating the file size is too large.
  expected: The system displays an error message indicating the uploaded file exceeds the maximum size limit.
