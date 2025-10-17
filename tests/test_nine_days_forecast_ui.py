from utils.driverr_actions import is_element_visible
from utils.driverr_actions import scroll_down_to_collect_elements_text
import re
from utils.utils import get_next_nine_days_date
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.common.by import By
from pytest_bdd import (
    given,
    scenarios,
    then,
    when,
)

scenarios('../features/nine_days_forecast.feature')

@given('slider images displayed')
def _(driver):
    visible = is_element_visible(driver, AppiumBy.ACCESSIBILITY_ID, 'New radar imagery widget')
    assert  visible == True

@when('navigate to 9 day forecast page')
def _(driver):
    slider_next_button = driver.find_element(By.ID, 'hko.MyObservatory_v1_0:id/exit_btn')
    slider_next_button.click()
    slider_next_button.click()
    slider_next_button.click()
    navigator_button = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'Navigate up')
    navigator_button.click()
    forecast_services_button = driver.find_element(By.XPATH, '(//android.widget.ImageButton[@content-desc="Expand"])[2]')
    forecast_services_button.click()
    # 结合 resource-id 和 text 双重保障
    nine_days_forecast_button = driver.find_element(AppiumBy.XPATH,
                                  '//android.widget.TextView[@resource-id="hko.MyObservatory_v1_0:id/title" and @text="9-Day Forecast"]')
    nine_days_forecast_button.click()

@then('page displayed 9 days forecast data')
def _(driver):
    conclusion_forecast_area_visible = is_element_visible(driver, By.ID, 'hko.MyObservatory_v1_0:id/mainAppSevenDayGenSit')
    assert conclusion_forecast_area_visible == True
    conclusion_text_area = driver.find_element(By.ID, 'hko.MyObservatory_v1_0:id/mainAppSevenDayGenSit')
    assert conclusion_text_area.text != ''

    nine_days = get_next_nine_days_date()
    
    first_date = list(nine_days)[0]
    last_date = list(nine_days)[-1]

    first_date_xpath = '//android.widget.TextView[@resource-id="hko.MyObservatory_v1_0:id/sevenday_forecast_date"' + ' and @text="' + first_date + '"]'
    # # 如果知道元素类型，可以指定 class
    last_nine_date_xpath = '//android.widget.TextView[@resource-id="hko.MyObservatory_v1_0:id/sevenday_forecast_date"' + ' and @text="' + last_date + '"]'
    assert is_element_visible(driver, By.XPATH, first_date_xpath) == True

    validation_list = {
        'temp': [By.ID, 'hko.MyObservatory_v1_0:id/sevenday_forecast_temp'],
        'humidity': [By.ID, 'hko.MyObservatory_v1_0:id/sevenday_forecast_rh'],
        'level': [By.ID, 'hko.MyObservatory_v1_0:id/psrText'],
        'wind': [By.ID, 'hko.MyObservatory_v1_0:id/sevenday_forecast_wind'],
        'details': [By.ID, 'hko.MyObservatory_v1_0:id/sevenday_forecast_details'],
        'date': [By.ID, 'hko.MyObservatory_v1_0:id/sevenday_forecast_date'],
        'day_of_week': [By.ID, 'hko.MyObservatory_v1_0:id/sevenday_forecast_day_of_week']

    }
    result = scroll_down_to_collect_elements_text(driver, validation_list, max_scroll_times=6)
    print(result)
    for key, value in result.items():
        if key == 'temp':
            for each_temp in value:
                assert re.match(r'^\d+\s*-\s*\d+°C$', each_temp), "字符串不符合温度格式"
        if key == 'humidity':
            for each_humidity in value:
                assert re.match(r'^\d+\s*-\s*\d+%$', each_humidity), "字符串不符合湿度格式"
        if key == 'wind':
            for each_wind in value:
                assert 'force' in each_wind
        if key == 'level':
            for each_level in value:
                assert each_level in ['Low', 'Medium Low', 'Medium', 'High', 'Medium High']
        if key == 'details':
            for each_detail in value:
                assert each_detail != ''
    
    assert is_element_visible(driver, By.XPATH, last_nine_date_xpath) == True