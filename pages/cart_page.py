from selenium.webdriver.common.by import By  
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
class CartPage:
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver,1)

    cart_items = (By.CLASS_NAME, "cart_item")
    checkout_button = (By.ID, "checkout")
    continue_button = (By.ID, "continue-shopping")
    
    def get_cart_items(self):
        return self.driver.find_elements(*self.cart_items)

    def get_cart_count(self):
        return len(self.get_cart_items())

    def remove_backpack(self):
        self.driver.find_element(By.ID, "remove-sauce-labs-backpack").click()

    def click_checkout(self):
        try:
            button=self.wait.until(EC.element_to_be_clickable(self.checkout_button))
            button.click()
        except TimeoutException:
            print ("Checkout button was not clickable")
            raise


    def continue_shopping(self):
        self.driver.find_element(*self.continue_button).click()