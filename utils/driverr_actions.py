import os
import re
from time import sleep
from utils.utils import get_next_nine_days_date
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

def is_element_visible(driver, by, locator, timeout=10):
    """
    判断元素是否存在并可见

    :param driver: Appium WebDriver 对象
    :param by: 定位方式，例如 By.ID
    :param locator: 元素定位值
    :param timeout: 超时时间（秒）
    :return: True 表示存在且可见，False 表示不存在或不可见
    """
    try:
        WebDriverWait(driver, timeout).until(
            EC.visibility_of_element_located((by, locator))
        )
        return True
    except TimeoutException:
        return False

def scroll_down_until_element_present(driver, by, locator, max_scroll_times=10):
    """
    滚动当前页面查找由 (by, locator) 指定的元素。
    在最多 max_scroll_times 次滑动内找到则返回 True，否则返回 False。
    """
    # 初始可见性快速检查（使用统一的可见性判断）
    if is_element_visible(driver, by, locator):
        return True

    attempts = 0
    while attempts < max_scroll_times:
        size = driver.get_window_size()
        start_x = int(size['width'] * 0.5)
        start_y = int(size['height'] * 0.8)
        end_y = int(size['height'] * 0.3)

        driver.swipe(start_x, start_y, start_x, end_y, 400)

        # 滑动后等待页面渲染
        sleep(0.5)

        # 滑动后再次检测（短超时，避免整体阻塞过久）
        if is_element_visible(driver, by, locator, timeout=3):
            return True

        attempts += 1

    return False

def scroll_down_to_collect_elements_text(driver, by_locator_dict, max_scroll_times=10):
    # 结果字典初始化为每个 key 一个空列表
    text_result = {key: [] for key in by_locator_dict.keys()}

    def collect_once():
        # 在当前可视区域收集所有匹配文本，多元素使用 find_elements 全量抓取
        for key, value in by_locator_dict.items():
            by_strategy, locator_string = value[0], value[1]
            try:
                elements = driver.find_elements(by_strategy, locator_string)
                for elem in elements:
                    try:
                        txt = (elem.text or '').strip()
                    except Exception:
                        txt = ''
                    if txt and (not text_result[key] or text_result[key][-1] != txt):
                        # 仅在非空且非连续重复时追加，避免列表爆炸式重复
                        text_result[key].append(txt)
            except Exception:
                # 本次屏幕没有匹配元素，忽略
                continue

    # 先在初始可视区域收集一次
    collect_once()

    attempts = 0
    while attempts < max_scroll_times:
        size = driver.get_window_size()
        start_x = int(size['width'] * 0.5)
        start_y = int(size['height'] * 0.8)
        end_y = int(size['height'] * 0.3)

        driver.swipe(start_x, start_y, start_x, end_y, 400)

        # 滑动后等待页面渲染
        sleep(0.5)

        # 收集本次滑动后可见元素文本
        collect_once()

        attempts += 1

    return text_result
    