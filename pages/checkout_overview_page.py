from selenium.webdriver.common.by import By
from decimal import Decimal

class CheckoutOverviewPage:

    def __init__(self, driver):
        self.driver = driver

    item_prices = (By.CLASS_NAME, "inventory_item_price")
    subtotal_label = (By.CLASS_NAME, "summary_subtotal_label")
    tax_label = (By.CLASS_NAME, "summary_tax_label")
    total_label = (By.CLASS_NAME, "summary_total_label")
    finish_button = (By.ID, "finish")
    def get_item_prices(self):
        return self.driver.find_elements(*self.item_prices)

    def get_subtotal(self):
        text = self.driver.find_element(*self.subtotal_label).text
        return Decimal(text.split("$")[1])

    def get_tax(self):
        text = self.driver.find_element(*self.tax_label).text
        return Decimal(text.split("$")[1])

    def get_total(self):
        text = self.driver.find_element(*self.total_label).text
        return Decimal(text.split("$")[1])

    def click_finish(self):
        self.driver.find_element(*self.finish_button).click()