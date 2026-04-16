from playwright.sync_api import Page, expect

class TransferFundsPage:
    def __init__(self, page: Page):
        self.page = page
        self.transfer_funds_link = page.locator("a[href='transfer.htm']")
        self.from_account = page.locator("#fromAccountId")
        self.to_account = page.locator("#toAccountId")
        self.amount = page.locator("#amount")
        self.transfer_button = page.locator("input[value='Transfer']")
        self.success_message = page.locator("#rightPanel h1")

    def navigate_to_transfer(self):
        self.transfer_funds_link.click()

    def transfer_money(self, amount: str = "100"):
        # Select first two accounts (usually they exist for demo user)
        self.from_account.select_option(index=0)
        self.to_account.select_option(index=1)
        
        self.amount.fill(amount)
        self.transfer_button.click()

    def should_show_success(self):
        # More precise locator for success message
        success_header = self.page.locator("h1.title", has_text="Transfer Complete!")
        expect(success_header).to_be_visible(timeout=10000)
        print("✅ Transfer completed successfully!")