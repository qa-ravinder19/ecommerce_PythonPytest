class CartPage:

    def __init__(self, page):
        self.page = page
        self.product_name = "//tbody/tr/td[2]/h4/a"
        self.proceed_to_checkout_button = "//a[text()='Proceed To Checkout']"
        self.place_order_button = "//a[text()='Place Order']"
        self.name_payment = "//input[@name='name_on_card']"
        self.card_number_payment = "//input[@name='card_number']"
        self.cvc_payment = "//input[@name='cvc']"
        self.exp_month_payment = "//input[@name='expiry_month']"
        self.exp_year_payment = "//input[@name='expiry_year']"
        self.pay_confirm_order_button = '#submit'
        self.order_place_success_message = "//p[contains(text(), 'order has been confirmed')]"
        self.download_invoice_button = "//a[text()='Download Invoice']"
        self.continue_button = "//a[text()='Continue']"

    def get_product_name(self):
        return self.page.locator(self.product_name).text_content()

    def proceed_to_checkout(self):
        self.page.click(self.proceed_to_checkout_button)
        self.page.click(self.place_order_button)

    def payment(self, name, card_number, cvc, exp_month, exp_year):
        self.page.fill(self.name_payment, name)
        self.page.fill(self.card_number_payment, card_number)
        self.page.fill(self.cvc_payment, cvc)
        self.page.fill(self.exp_month_payment, exp_month)
        self.page.fill(self.exp_year_payment, exp_year)
        self.page.click(self.pay_confirm_order_button)

    def get_order_place_success_message(self):
        return self.page.locator(self.order_place_success_message).text_content()

    def download_invoice(self):
        with self.page.expect_download() as download_info:
            self.page.click(self.download_invoice_button)
        download = download_info.value
        download.save_as("Downloads/" + download.suggested_filename)

    def continue_button_click(self):
        self.page.click(self.continue_button)
