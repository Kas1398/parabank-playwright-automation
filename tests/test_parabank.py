from pages.login_page import LoginPage
from pages.account_overview_page import AccountOverviewPage
from pages.transfer_funds_page import TransferFundsPage
from pages.bill_pay_page import BillPayPage
from config import DEMO_USERNAME, DEMO_PASSWORD

def test_stable_banking_flow(page):
    """Stable End-to-End Banking Flow using demo user"""
    
    login_page = LoginPage(page)
    account_page = AccountOverviewPage(page)
    transfer_page = TransferFundsPage(page)
    bill_page = BillPayPage(page)

    # Step 1: Login with stable demo user
    login_page.navigate()
    login_page.login(DEMO_USERNAME, DEMO_PASSWORD)
    
    # Wait for page to fully load
    page.wait_for_load_state("networkidle", timeout=10000)
    
    account_page.should_be_loaded()

    # Step 2: Transfer Funds
    transfer_page.navigate_to_transfer()
    transfer_page.transfer_money("150")
    transfer_page.should_show_success()

    # Step 3: Bill Pay
    bill_page.navigate_to_bill_pay()
    bill_page.pay_bill("75")
    bill_page.should_show_success()

    print("🎉 Stable Parabank Banking Flow (Login + Transfer + Bill Pay) - PASSED!")