from playwright.sync_api import Page, expect

class AccountOverviewPage:
    def __init__(self, page: Page):
        self.page = page
        # Most reliable locator for success after login
        self.success_indicator = page.locator("h1.title", has_text="Accounts Overview")

    def should_be_loaded(self):
        expect(self.success_indicator).to_be_visible(timeout=15000)
        print("✅ Account Overview page loaded successfully")