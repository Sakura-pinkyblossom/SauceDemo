from decimal import Decimal
from pages.checkout_overview_page import CheckoutOverviewPage
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
import time
def test_checkout_total(driver, base_url):
    driver.get(base_url)
    
    LoginPage(driver).login("standard_user", "secret_sauce")
    products = InventoryPage(driver)
    products.add_backpack_to_cart()
    products.add_bikelight_to_cart()
    products.open_cart()
    cart = CartPage(driver)
    cart.click_checkout()
    checkout = CheckoutPage(driver)
    checkout.enter_customer_info("Davis", "Tan", "12345")
    time.sleep(1)
    checkout.click_continue()
    overview = CheckoutOverviewPage(driver)
    # Get all product prices
    prices = overview.get_item_prices()

    item_values = [Decimal(p.text.replace("$", "")) for p in prices]

    print("Item Prices:", item_values)

    # Calculate subtotal
    expected_subtotal = sum(item_values)

    actual_subtotal = overview.get_subtotal()

    print("Expected Subtotal:", expected_subtotal)
    print("Actual Subtotal:", actual_subtotal)

    assert actual_subtotal == expected_subtotal

    # Get tax
    tax = overview.get_tax()

    print("Tax:", tax)

    # Calculate total including tax
    expected_total = expected_subtotal + tax

    actual_total = overview.get_total()

    print("Expected Total:", expected_total)
    print("Actual Total:", actual_total)

    assert actual_total == expected_total

    print("Checkout Total Test Passed!")