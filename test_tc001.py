from playwright.sync_api import sync_playwright
from pages.homepage import HomePage
from pages.signup_login_page import SignupLoginPage
from pages.common_methods import CommonMethods


new_user_email = f"test_email_{CommonMethods.get_local_time()}@gmail.com"

def test_register_and_delete_user():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context( 
            viewport={"width": 1920, "height": 1080},
            extra_http_headers={
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36"
            }
        )
        page = context.new_page()
        
        # Open the website
        page.goto('http://automationexercise.com')
        page.wait_for_load_state()

        homepage = HomePage(page)
        signup_login_page = SignupLoginPage(page)

        # Navigate to the Signup / Login page
        homepage.navigated_to_signup_login()

        # Get and print the heading for the signup section
        heading = signup_login_page.get_new_user_signup_heading()
        print(f"Heading for Signup Section: {heading}")
        assert 'New User Signup!' in heading

        # Create new user
        print(f"New User email: {new_user_email}")
        signup_login_page.create_new_user('test', new_user_email)
        signup_login_page.create_account_form('Test@123', '18', 'January', '1998', 'test', 'test', 'test address', 'test', 'test city', '155441', '9876543210')
        signup_login_page.click_on_create_account_button()

        # Validate success message for account creation
        success_message = signup_login_page.account_create_success_message()
        print(f"Success message while account creation: {success_message}")
        assert 'Account Created!' in success_message

        signup_login_page.continue_button_click()

        # Validate logged username
        logged_username = homepage.get_logged_username()
        print(f"Logged username: {logged_username}")
        assert 'Logged in as test' in logged_username

        # Delete created user
        homepage.delete_logged_user()

        # Validate success message for account deletion
        delete_success = homepage.delete_success_message()
        print(f"Success message while deleting logged account: {delete_success}")
        assert 'Account Deleted!' in delete_success

        browser.close()
