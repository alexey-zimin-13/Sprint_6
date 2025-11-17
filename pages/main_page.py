from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from urls import *
import allure

class MainPage(BasePage):

    @allure.step("Открыть главную страницу по базовому URL")
    def open_page(self):
        self.open(BASE_URL)

    @allure.step("Принять куки")
    def accept_cookie(self):
        try:
            self.click_element(MainPageLocators.ACCEPT_COOKIE)
        except:
            pass
    
    @allure.step("Нажать на логотип 'Яндекс'")
    def click_yandex_logo(self):
        self.click_element(MainPageLocators.YANDEX_LOGO)

    @allure.step("Нажать на логотип 'Самокат'")
    def click_scooter_logo(self):
        self.click_element(MainPageLocators.SCOOTER_LOGO)

    @allure.step("Нажать кнопку 'Заказать'")
    def click_order_button(self, button):
        if button == "header":
            self.click_element(MainPageLocators.ORDER_BUTTON_HEADER)
        else:
            self.click_element(MainPageLocators.ORDER_BUTTON_FOOTER)

    @allure.step("Нажать на вопрос {question_num} в блоке 'Вопросы о важном'")
    def click_faq_question(self, question_num):
        locator = getattr(MainPageLocators, f'ACCORDION_HEADING_{question_num}')
        self.click_element(locator)

    @allure.step("Получить текст ответа {question_num} в блоке 'Вопросы о важном'")
    def get_answer_text(self, question_num):
        locator = getattr(MainPageLocators, f'ACCORDION_PANEL_{question_num}')
        element = self.find_element(locator)
        return element.text.strip()

    @allure.step("Проверить открытие вкладки Дзен")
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
    
    @allure.step("Нажать на логотип 'Самокат'")    
    def click_samokat_button(self):
        self.click_element(MainPageLocators.SCOOTER_LOGO)  
