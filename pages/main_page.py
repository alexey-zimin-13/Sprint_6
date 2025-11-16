from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from urls import *

class MainPage(BasePage):

    def open_page(self):
        self.open(BASE_URL)

    def accept_cookie(self):
        try:
            self.click_element(MainPageLocators.ACCEPT_COOKIE)
        except:
            pass

    def click_yandex_logo(self):
        self.click_element(MainPageLocators.YANDEX_LOGO)

    def click_scooter_logo(self):
        self.click_element(MainPageLocators.SCOOTER_LOGO)

    def click_order_button(self, button):
        if button == "header":
            self.click_element(MainPageLocators.ORDER_BUTTON_HEADER)
        else:
            self.click_element(MainPageLocators.ORDER_BUTTON_FOOTER)

    def click_faq_question(self, question_num):
        locator = getattr(MainPageLocators, f'ACCORDION_HEADING_{question_num}')
        self.click_element(locator)

    def get_answer_text(self, question_num):
        locator = getattr(MainPageLocators, f'ACCORDION_PANEL_{question_num}')
        element = self.find_element(locator)
        return element.text.strip()

    def check_yandex_tab(self):
        self.click_element(MainPageLocators.YANDEX_LOGO)
        try:
            self.find_element(MainPageLocators.DZEN_BUTTON)
        except:
            pass

        expected_url = 'dzen.ru'
        
        all_windows = self.driver.window_handles
        for window in all_windows:
            self.driver.switch_to.window(window)
        current_url = self.driver.current_url.lower()
        if expected_url in current_url:
            return True  
        return False  
        
    def click_samokat_button(self):
        self.click_element(MainPageLocators.SCOOTER_LOGO)  
