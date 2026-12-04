
from pages.login_page import LoginPage
def test_valid_login(driver, base_url):
    driver.get(base_url)
    
    login = LoginPage(driver)
    
    login.login("standard_user", "secret_sauce")
    
    assert "inventory" in driver.current_url
   

def test_locked_user(driver, base_url):
    driver.get(base_url)
    
    login = LoginPage(driver)
    
    login.login("locked_out_user", "secret_sauce")
    
    assert "locked out" in login.get_error_message()

def test_logout(driver, base_url):
    driver.get(base_url)
    
    login = LoginPage(driver)
    
    login.login("standard_user", "secret_sauce")

    login.logout()
    assert driver.current_url == base_url
