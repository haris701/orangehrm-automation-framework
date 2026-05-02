from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage  

def test_valid_login(driver):
    login_page = LoginPage(driver)
    login_page.login("Admin", "admin123")
    dashboard_page = DashboardPage(driver)
    assert dashboard_page.is_dashboard_displayed(), "Dashboard should be displayed after valid login"

    