from playwright.sync_api import sync_playwright
from pages.homepage import HomePage
from pages.signup_login_page import SignupLoginPage

# browser = None
# context = None
# page = None

def test_register_user_with_existing_email():
    # global browser, context, page
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context( 
            viewport={"width": 1920, "height": 1080},
            extra_http_headers={
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36"
            }
        )
        page = context.new_page()

        # Navigate to the URL
        page.goto("http://automationexercise.com")
        page.wait_for_load_state()

        homepage = HomePage(page)
        signup_login_page = SignupLoginPage(page)

        # Navigate to Signup/Login page via navigation link
        homepage.navigated_to_signup_login()

        # Validate new user signup heading
        heading = signup_login_page.get_new_user_signup_heading()
        print(f"Heading for Signup Section: {heading}")
        assert 'New User Signup!' in heading

        # Try creating user with an existing email
        existing_email = "st.qa08@gmail.com"
        print(f"User email: {existing_email}")
        signup_login_page.create_new_user("test", existing_email)

        # Validate error message for existing email
        error_message = signup_login_page.get_error_message()
        print(f"Error Message: {error_message}")
        assert 'Email Address already exist!' in error_message

        browser.close()

def test_login_with_valid_credentials():
    # global  page, browser
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(
            viewport={"width": 1920, "height": 1080},
            extra_http_headers={
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36"
            }
        )
        page = context.new_page()

        # Navigate to the URL
        page.goto("http://automationexercise.com")
        page.wait_for_load_state()

        homepage = HomePage(page)
        signup_login_page = SignupLoginPage(page)

        # Navigate to Signup/Login page via navigation link
        homepage.navigated_to_signup_login()

        # Perform login with valid credentials
        signup_login_page.user_login("st.qa08@gmail.com", "Test@123")

        # Validate successful login - check the logged-in username
        logged_username = homepage.get_logged_username()
        print(f"Logged username: {logged_username}")
        assert 'Logged in as test' in logged_username

        browser.close()

# Running the tests
if __name__ == "__main__":
    test_register_user_with_existing_email()
    test_login_with_valid_credentials()
