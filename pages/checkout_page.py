from selenium.webdriver.common.by import By

class CheckoutPage:

    def __init__(self, driver):
        self.driver = driver
    
    first_name = (By.ID, "first-name")
    last_name = (By.ID, "last-name")
    postal_code = (By.ID, "postal-code")
    continue_button = (By.ID, "continue")
    
    error_message = (By.CSS_SELECTOR, "[data-test='error']")
    complete_message = (By.CLASS_NAME, "complete-header")
    item_total = (By.CLASS_NAME, "summary_subtotal_label")
    
    def enter_customer_info(self, first, last, postal):
        self.driver.find_element(*self.first_name).send_keys(first)
        self.driver.find_element(*self.last_name).send_keys(last)
        self.driver.find_element(*self.postal_code).send_keys(postal)
    
    def click_continue(self):
        self.driver.find_element(*self.continue_button).click()
    
    
    
    
    def get_error_message(self):
        return self.driver.find_element(*self.error_message).text
    
    def get_complete_message(self):
        return self.driver.find_element(*self.complete_message).text
    
    def get_item_total(self):
        return self.driver.find_element(*self.item_total).text

    