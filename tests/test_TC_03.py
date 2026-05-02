from pages.login_page import LoginPage

def test_empty_fields(driver):
    login_page = LoginPage(driver)
    login_page.login("", "")
    assert login_page.get_required_message() == "Required", "Expected 'Required' message for empty fields"