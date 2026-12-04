from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.checkout_overview_page import CheckoutOverviewPage
import time
def test_successful_checkout(driver, base_url):

    driver.get(base_url)

    LoginPage(driver).login("standard_user", "secret_sauce")

    products = InventoryPage(driver)
    products.add_backpack_to_cart()
    products.open_cart()

    cart = CartPage(driver)
    cart.click_checkout()

    checkout = CheckoutPage(driver)
    chkoverview = CheckoutOverviewPage(driver)
    checkout.enter_customer_info("Davis", "Tan", "12345")
    time.sleep(1)
    checkout.click_continue()

    assert "checkout-step-two" in driver.current_url

    chkoverview.click_finish()

    assert checkout.get_complete_message() == "Thank you for your order!"

def test_checkout_without_first_name(driver, base_url):
    driver.get(base_url)

    LoginPage(driver).login("standard_user", "secret_sauce")

    products = InventoryPage(driver)
    products.add_backpack_to_cart()
    products.open_cart()

    cart = CartPage(driver)
    
    cart.click_checkout()

    checkout = CheckoutPage(driver)

    checkout.enter_customer_info("", "Tan", "12345")

    checkout.click_continue()

    assert "First Name is required" in checkout.get_error_message()