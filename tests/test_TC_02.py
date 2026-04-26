from pages.login_page import LoginPage

def test_invalid_login(driver):
    login_page = LoginPage(driver)
    login_page.login("Admin", "wrongpassword")
    assert login_page.get_error_message() == "Invalid credentials", "Expected error message for invalid login"
    