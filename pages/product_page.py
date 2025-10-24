class ProductPage:

    def __init__(self, page):
        self.page = page
        self.all_product_heading = "//h2[text()='All Products']"
        self.all_products_count = ".product-image-wrapper"
        self.product_name = "//div[@class='product-information']/h2"
        self.product_category = "//div[@class='product-information']/p[1]"
        self.product_price = "//div[@class='product-information']/span/span"
        self.product_availability = "//div[@class='product-information']/p[2]"
        self.add_to_cart_button = "//div[@class='product-information']/span/button"
        self.model_text_added = "//div[@id='cartModal']/div/div/div[1]/h4"
        self.continue_shopping_button = "//button[text()='Continue Shopping']"

    def get_all_product_heading(self):
        return self.page.locator(self.all_product_heading).text_content()

    def get_all_products_count(self):
        return self.page.locator(self.all_products_count).count()

    def get_view_product_button_xpath(self, product_name):
        return f"//p[text()='{product_name}']/following::div[@class='choose'][1]"

    def view_product(self, product_name):
        product_button_xpath = self.get_view_product_button_xpath(product_name)
        self.page.click(product_button_xpath)

    def get_product_name(self):
        return self.page.locator(self.product_name).text_content()

    def get_product_category(self):
        return self.page.locator(self.product_category).text_content()

    def get_product_price(self):
        return self.page.locator(self.product_price).text_content()

    def get_product_availability(self):
        return self.page.locator(self.product_availability).text_content()

    def product_add_to_cart(self):
        self.page.click(self.add_to_cart_button)

    def get_model_text_added(self):
        return self.page.locator(self.model_text_added).text_content()

    def continue_shopping(self):
        self.page.click(self.continue_shopping_button)
