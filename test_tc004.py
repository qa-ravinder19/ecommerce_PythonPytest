from playwright.sync_api import sync_playwright
from pages.homepage import HomePage
from pages.signup_login_page import SignupLoginPage
from pages.cart_page import CartPage

def test_verify_place_order_functionality():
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
        cart = CartPage(page)

        # Navigate to Signup/Login page via navigation link
        homepage.navigated_to_signup_login()

        # Login
        signup_login_page.user_login("st.qa08@gmail.com", "Test@123")

        # Navigate to Cart page
        homepage.navigated_to_cart_page()

        # Proceed to Checkout
        cart.proceed_to_checkout()

        # Payment details
        cart.payment("test", "4242424242424242", "456", "11", "2030")

        # Verify order success message
        order_place_message = cart.get_order_place_success_message()
        print(f"Order Success Message: {order_place_message}")
        assert 'Congratulations! Your order has been confirmed!' in order_place_message

        # Download Invoice
        cart.download_invoice()

        # Continue shopping
        cart.continue_button_click()

        # Close the browser
        browser.close()

# Running the test
if __name__ == "__main__":
    test_verify_place_order_functionality()
