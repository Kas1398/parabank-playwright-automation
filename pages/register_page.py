from playwright.sync_api import Page, expect
import time

class RegisterPage:
    def __init__(self, page: Page):
        self.page = page
        # More reliable locator for Register link
        self.register_link = page.get_by_text("Register", exact=True)
        
        self.first_name = page.locator("input[name='customer.firstName']")
        self.last_name = page.locator("input[name='customer.lastName']")
        self.address = page.locator("input[name='customer.address.street']")
        self.city = page.locator("input[name='customer.address.city']")
        self.state = page.locator("input[name='customer.address.state']")
        self.zip_code = page.locator("input[name='customer.address.zipCode']")
        self.phone = page.locator("input[name='customer.phoneNumber']")
        self.ssn = page.locator("input[name='customer.ssn']")
        self.username = page.locator("input[name='customer.username']")
        self.password = page.locator("input[name='customer.password']")
        self.confirm_password = page.locator("input[name='repeatedPassword']")
        self.register_button = page.locator("input[value='Register']")

        self.success_title = page.locator("h1.title")

    def navigate_to_register(self):
        self.register_link.click()

    def register_new_user(self):
        timestamp = str(int(time.time()))[-6:]
        username = f"chris_test_{timestamp}"

        self.first_name.fill("Chris")
        self.last_name.fill("Tester")
        self.address.fill("123 Helsinki Street")
        self.city.fill("Helsinki")
        self.state.fill("Uusimaa")
        self.zip_code.fill("00100")
        self.phone.fill("0401234567")
        self.ssn.fill("123-45-6789")

        self.username.fill(username)
        self.password.fill("Test@123")
        self.confirm_password.fill("Test@123")

        self.register_button.click()
        
        return username

    def should_show_success(self, expected_username: str):
        expect(self.success_title).to_have_text(f"Welcome {expected_username}", timeout=15000)
        print(f"✅ New user '{expected_username}' registered successfully!")