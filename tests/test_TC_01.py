from pages.login_page import LoginPage

def test_valid_login(driver):
    login_page = LoginPage(driver)
    login_page.login("Admin", "admin123")
    dashboard_text = login_page.get_dashboard_text()
    assert dashboard_text == "Dashboard", f"Expected Dashboard header, got: {dashboard_text}"