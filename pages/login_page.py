from playwright.sync_api import Page, expect

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username = page.locator("input[name='username']")
        self.password = page.locator("input[name='password']")
        self.login_button = page.locator("input[value='Log In']")
        self.register_link = page.locator("a[href='register.htm']")
        self.error_message = page.locator(".error")

    def navigate(self):
        self.page.goto("https://parabank.parasoft.com/parabank/index.htm", wait_until="networkidle")

    def login(self, username: str, password: str):
        self.username.fill(username)
        self.password.fill(password)
        self.login_button.click()