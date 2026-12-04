from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

class InventoryPage:
    def __init__(self, driver):
        self.driver = driver

    product_items = (By.CLASS_NAME, "inventory_item")
    sort_dropdown = (By.CLASS_NAME, "product_sort_container")
    cart_icon = (By.CLASS_NAME, "shopping_cart_link")
    item_prices = (By.CLASS_NAME, "inventory_item_price")
    add_backpack =(By.ID,"add-to-cart-sauce-labs-backpack")
    add_Bikelight = (By.ID, "add-to-cart-sauce-labs-bike-light")
    def get_product_count(self):
        return len(self.driver.find_elements(*self.product_items))

    def sort_by_price_low_to_high(self):
        dropdown = self.driver.find_element(*self.sort_dropdown)
        Select(dropdown).select_by_value("lohi")

    def add_backpack_to_cart(self):
        self.driver.find_element(*self.add_backpack).click()

    def add_bikelight_to_cart(self):
        self.driver.find_element(*self.add_Bikelight).click()

    def open_cart(self):
        self.driver.find_element(*self.cart_icon).click()

    def get_prices(self):
        return (self.driver.find_elements(*self.item_prices))