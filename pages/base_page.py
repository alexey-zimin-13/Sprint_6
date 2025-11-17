from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)

    def find_element(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click_element(self, locator):
        element = self.find_element(locator)
        element.click()

    def input_text(self, locator, text):
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def is_element_visible(self, locator):
        try:
            element = self.find_element(locator)
            return element.is_displayed()
        except TimeoutException:
            return False

    def get_current_url(self):
        return self.driver.current_url

    def open(self, url):
        self.driver.get(url)
    
    def find_new_tab(self, driver):
        original_handles = driver.window_handles
        self.click_element(MainPageLocators.YANDEX_LOGO) 
        return self.wait.until(EC.new_window_is_opened(original_handles))
