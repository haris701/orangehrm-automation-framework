from pages.login_page import LoginPage

def test_valid_login(driver):
    login_page = LoginPage(driver)
    login_page.login("tomsmith", "SuperSecretPassword!a")

    message = login_page.get_success_message()
    assert "You logged into a secure area!" in message
