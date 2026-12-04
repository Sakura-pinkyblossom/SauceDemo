from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
import time
def test_add_product_to_cart(driver, base_url):

    driver.get(base_url)

    LoginPage(driver).login("standard_user", "secret_sauce")

    products = InventoryPage(driver)

    products.add_backpack_to_cart()
    time.sleep(1)
    products.open_cart()

    cart = CartPage(driver)

    assert cart.get_cart_count() == 1

def test_remove_product_from_cart(driver, base_url):
    driver.get(base_url)
    
    LoginPage(driver).login("standard_user", "secret_sauce")
    
    products = InventoryPage(driver)
    
    products.add_backpack_to_cart()
    time.sleep(1)
    products.open_cart()
    
    cart = CartPage(driver)
    
    cart.remove_backpack()
    
    assert cart.get_cart_count() == 0