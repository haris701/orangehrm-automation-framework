from pages.login_page import LoginPage
from selenium.common.exceptions import NoSuchElementException, TimeoutException

def test_valid_login(driver):
    login_page = LoginPage(driver)
    login_page.login("tomsmith", "SuperSecretPassword!")

    message = login_page.get_success_message()
    assert "You logged into a secure area!" in message
    #implementation of try catch
    # try:
    #     login_page = LoginPage(driver)
    #     login_page.login("tomsmith", "SuperSecretPassword!")

    #     message = login_page.get_success_message()
    #     assert "You logged into a secure area!" in message
    #     print("Login test passed ✅")
    
    # except NoSuchElementException as e:
    #     print(f"Element not found: {e}")
    
    # except TimeoutException as e:
    #     print(f"Timeout occurred: {e}")
    
    # except AssertionError:
    #     print("Login message did not match expected value ❌")
    
    # except Exception as e:
    #     print(f"An unexpected error occurred: {e}")