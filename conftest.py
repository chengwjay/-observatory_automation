import pytest
import os
from appium import webdriver
from appium.options.android import UiAutomator2Options



@pytest.fixture(scope='function')
def driver():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    apk_path = os.path.join(current_dir, 'apk', 'myobservatory-5-16.apk')
    server_url = 'http://localhost:4723/wd/hub'
    desired_caps = {
        'platformName': 'Android',
        'deviceName': 'emulator-5554',
        'app': apk_path,
        'appActivity': '.AgreementPage',
        'appPackage': 'hko.MyObservatory_v1_0',
        'unicodeKeyboard': True,
        'automationName': 'UiAutomator2',
        'keep_alive': False,
        'noSign': True,
        'autoGrantPermissions': True,
        'noReset': True,
        'fullReset': False
    }
    options = UiAutomator2Options().load_capabilities(desired_caps)
    driver = webdriver.Remote(command_executor=server_url, options=options)
    yield driver
    driver.quit()