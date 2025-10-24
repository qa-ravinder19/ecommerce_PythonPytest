class HomePage:
    def __init__(self, page):
        self.page = page
        self.signup_login_button = "//a[text()=' Signup / Login']"
        self.logged_user = "//div[@class='shop-menu pull-right']/ul/li[10]/a"
        self.delete_user = "//div[@class='shop-menu pull-right']/ul/li[5]/a"
        self.delete_user_heading = "//h2[@data-qa='account-deleted']/b"
        self.continue_button = "//a[text()='Continue']"
        self.product_link = "//li/a[text()=' Products']"
        self.cart_link = "//li/a[text()=' Cart']"

    def navigated_to_signup_login(self):
        self.page.locator(self.signup_login_button).click()

    def get_logged_username(self):
        return self.page.locator(self.logged_user).text_content()

    def delete_logged_user(self):
        self.page.locator(self.delete_user).click()

    def delete_success_message(self):
        return self.page.locator(self.delete_user_heading).text_content()

    def continue_button_click(self):
        self.page.locator(self.continue_button).click()

    def navigated_to_product_page(self):
        self.page.click(self.product_link)

    def navigated_to_cart_page(self):
        self.page.click(self.cart_link)
