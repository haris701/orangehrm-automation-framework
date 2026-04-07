import pytest
import os
from utils.driver_factory import get_driver
from utils.config_reader import read_config
from datetime import datetime

@pytest.fixture(scope="function")
def driver(request):
    config = read_config()
    driver = get_driver(config["browser"])
    driver.get(config["base_url"])

    yield driver

    driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("driver")
        if driver:
            if not os.path.exists("screenshots"):
                os.makedirs("screenshots")

            file_name = datetime.now().strftime("%Y%m%d_%H%M%S") + ".png"
            driver.save_screenshot(f"screenshots/{file_name}")
