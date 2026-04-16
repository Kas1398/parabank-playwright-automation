from playwright.sync_api import Page, expect

class BillPayPage:
    def __init__(self, page: Page):
        self.page = page
        self.bill_pay_link = page.locator("a[href='billpay.htm']")
        self.payee_name = page.locator("input[name='payee.name']")
        self.address = page.locator("input[name='payee.address.street']")
        self.city = page.locator("input[name='payee.address.city']")
        self.state = page.locator("input[name='payee.address.state']")
        self.zip_code = page.locator("input[name='payee.address.zipCode']")
        self.phone = page.locator("input[name='payee.phoneNumber']")
        self.account_number = page.locator("input[name='payee.accountNumber']")
        self.verify_account = page.locator("input[name='verifyAccount']")
        self.amount = page.locator("input[name='amount']")
        self.send_payment_button = page.locator("input[value='Send Payment']")
        self.success_message = page.locator("h1.title", has_text="Bill Payment Complete")

    def navigate_to_bill_pay(self):
        self.bill_pay_link.click()

    def pay_bill(self, amount: str = "50"):
        self.payee_name.fill("Electricity Company")
        self.address.fill("123 Main Street")
        self.city.fill("Helsinki")
        self.state.fill("Uusimaa")
        self.zip_code.fill("00100")
        self.phone.fill("0401234567")
        self.account_number.fill("123456")
        self.verify_account.fill("123456")
        self.amount.fill(amount)
        self.send_payment_button.click()

    def should_show_success(self):
        expect(self.success_message).to_be_visible(timeout=10000)
        print("✅ Bill Payment completed successfully!")