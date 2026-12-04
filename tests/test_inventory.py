from selenium.webdriver.support.select import Select
from selenium.webdriver.common.by import By
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_product_display(driver, base_url):
    driver.get(base_url)
    
    LoginPage(driver).login("standard_user", "secret_sauce")
    
    products = InventoryPage(driver)
    
    assert products.get_product_count() == 6
            
def test_sort_price_low_to_high(driver, base_url):
    driver.get(base_url)
    
    LoginPage(driver).login("standard_user", "secret_sauce")
    
    products = InventoryPage(driver)
    
    products.sort_by_price_low_to_high()
    
    #prices = driver.find_elements("class name", "inventory_item_price")
    prices = products.get_prices()
    
    price_values = [float(p.text.replace("$", "")) for p in prices]
    
    assert price_values == sorted(price_values)    
            
                
        