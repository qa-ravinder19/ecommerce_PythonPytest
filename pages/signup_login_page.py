class SignupLoginPage:
    
    def __init__(self, page):
        self.page = page
        
        # Login
        self.login_email_field = "//input[@data-qa='login-email']"
        self.login_password_field = "//input[@data-qa='login-password']"
        self.login_button = "//button[text()='Login']"
        
        # Sign-up
        self.new_user_signup_heading = "//h2[text()='New User Signup!']"
        self.signup_name = "//input[@data-qa='signup-name']"
        self.signup_email = "//input[@data-qa='signup-email']"
        self.signup_button = "//button[text()='Signup']"
        
        # Sign-up form
        self.title_mr = "#id_gender1"
        self.password_field = "#password"
        self.select_day = "#days"
        self.select_month = "#months"
        self.select_year = "#years"
        self.first_name_field = '#first_name'
        self.last_name_field = '#last_name'
        self.address1 = "#address1"
        self.state_field = '#state'
        self.city_field = '#city'
        self.zipcode_field = '#zipcode'
        self.mobile_no_field = '#mobile_number'
        self.create_account_button = "//button[text()='Create Account']"
        
        # Success message
        self.success_message = "//h2[@data-qa='account-created']/b"
        
        # Continue button
        self.continue_button = "//a[text()='Continue']"
        
        # Error - Email Address already exists!
        self.error_message = "//p[@style='color: red;']"

    def user_login(self, email, password):
        self.page.locator(self.login_email_field).fill(email)
        self.page.locator(self.login_password_field).fill(password)
        self.page.locator(self.login_button).click()

    def get_new_user_signup_heading(self):
        return self.page.locator(self.new_user_signup_heading).text_content()

    def create_new_user(self, name, email):
        self.page.locator(self.signup_name).fill(name)
        self.page.locator(self.signup_email).fill(email)
        self.page.locator(self.signup_button).click()

    def create_account_form(self, password, day, month, year, first_name, last_name, address, state, city, zipcode, mobile):
        self.page.locator(self.title_mr).check()  
        self.page.locator(self.password_field).fill(password)
        self.page.locator(self.select_day).select_option(value=day)
        self.page.locator(self.select_month).select_option(value=month)
        self.page.locator(self.select_year).select_option(value=year)
        self.page.locator(self.first_name_field).fill(first_name)
        self.page.locator(self.last_name_field).fill(last_name)
        self.page.locator(self.address1).fill(address)
        self.page.locator(self.state_field).fill(state)
        self.page.locator(self.city_field).fill(city)
        self.page.locator(self.zipcode_field).fill(zipcode)
        self.page.locator(self.mobile_no_field).fill(mobile)

    def click_on_create_account_button(self):
        self.page.locator(self.create_account_button).click()

    def account_create_success_message(self):
        return self.page.locator(self.success_message).text_content()

    def continue_button_click(self):
        self.page.locator(self.continue_button).click()

    def get_error_message(self):
        return self.page.locator(self.error_message).text_content()
