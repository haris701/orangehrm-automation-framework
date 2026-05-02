from selenium.webdriver.common.by import By
from pages.base_page import BasePage    

class DashboardPage(BasePage):
    dashboard_header = (By.XPATH, "//h6[text()='Dashboard']")
    time_at_work = (By.XPATH, "//p[text()='Time at Work']")
    my_actions = (By.XPATH, "//p[text()='My Actions']")
    quick_launch = (By.XPATH, "//p[text()='Quick Launch']")
    buzz_latest_posts = (By.XPATH, "//p[text()='Buzz Latest Posts']")
    employees_on_leave = (By.XPATH, "//p[text()='Employees on Leave']")
    employee_distribution_by_sub_unit = (By.XPATH, "//p[text()='Employee Distribution by Sub Unit']")
    employee_distribution_by_location = (By.XPATH, "//p[text()='Employee Distribution by Location']")

    def get_dashboard_text(self):
        return self.get_text(self.dashboard_header)

    def get_time_at_work_text(self):
        return self.get_text(self.time_at_work)
    
    def get_my_actions_text(self):
        return self.get_text(self.my_actions) 

    def get_quick_launch_text(self):
        return self.get_text(self.quick_launch)
    
    def get_buzz_latest_posts_text(self):
        return self.get_text(self.buzz_latest_posts)
    
    def get_employees_on_leave_text(self):
        return self.get_text(self.employees_on_leave)

    def get_employee_distribution_by_sub_unit_text(self):
        return self.get_text(self.employee_distribution_by_sub_unit)

    def get_employee_distribution_by_location_text(self):
        return self.get_text(self.employee_distribution_by_location)