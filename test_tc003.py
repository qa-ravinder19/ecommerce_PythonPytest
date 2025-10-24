from playwright.sync_api import sync_playwright
from pages.homepage import HomePage
from pages.signup_login_page import SignupLoginPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage

def test_verify_all_products_and_product_detail_page():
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
        product = ProductPage(page)
        cart = CartPage(page)

        # Navigate to Signup/Login page via navigation link
        homepage.navigated_to_signup_login()

        # Login
        signup_login_page.user_login("st.qa08@gmail.com", "Test@123")

        # Navigate to product page
        homepage.navigated_to_product_page()

        # Validate All Products Section Heading
        all_product_heading = product.get_all_product_heading()
        print(f"Section Heading: {all_product_heading}")
        assert 'All Products' in all_product_heading

        # Validate All Products Count
        product_count = product.get_all_products_count()
        print(f"All available products: {product_count}")
        assert product_count == 34

        # View Product: Men Tshirt
        product.view_product("Men Tshirt")

        # Validate Product Name
        product_name = product.get_product_name()
        print(f"Product Name: {product_name}")
        assert 'Men Tshirt' in product_name

        # Validate Product Category
        product_category = product.get_product_category()
        print(f"Product Category: {product_category}")
        assert 'Category: Men > Tshirts' in product_category

        # Validate Product Price
        product_price = product.get_product_price()
        print(f"Product Price: {product_price}")
        assert 'Rs. 400' in product_price

        # Validate Product Availability
        product_availability = product.get_product_availability()
        print(f"Product Availability: {product_availability}")
        assert 'In Stock' in product_availability

        # Add Product to Cart
        product.product_add_to_cart()

        # Validate Product Status While Adding to Cart
        add_to_cart_model_text = product.get_model_text_added()
        print(f"Product Status while adding in cart: {add_to_cart_model_text}")
        assert 'Added!' in add_to_cart_model_text

        # Continue Shopping
        product.continue_shopping()

        # Validate Cart Page
        homepage.navigated_to_cart_page()

        # Validate Product Name in Cart
        product_name_cart = cart.get_product_name()
        print(f"Product Name from Cart Page: {product_name_cart}")
        assert product_name in product_name_cart

        page.wait_for_timeout(5000) 

        browser.close()

# Running the test
if __name__ == "__main__":
    test_verify_all_products_and_product_detail_page()
