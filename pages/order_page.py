from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators
from selenium.webdriver.common.by import By
import allure

class OrderPage(BasePage):

    @allure.step("Ввести имя")
    def fill_name(self, name):
        self.input_text(OrderPageLocators.NAME_INPUT, name)

    @allure.step("Ввести фамилию")
    def fill_lastname(self, lastname):
        self.input_text(OrderPageLocators.LAST_NAME_INPUT, lastname)

    @allure.step("Ввести адрес")
    def fill_address(self, address):
        self.input_text(OrderPageLocators.ADDRESS_INPUT, address)

    @allure.step("Выбрать станцию метро")
    def fill_metro(self, metro):
        metro_locator = (OrderPageLocators.METRO_OPTION[0], OrderPageLocators.METRO_OPTION[1].format(metro=metro))
        self.click_element(OrderPageLocators.METRO_SELECTOR)
        self.click_element(metro_locator)

    @allure.step("Ввести номер телефона")
    def fill_phone(self, phone):
        self.input_text(OrderPageLocators.PHONE_INPUT, phone)

    @allure.step("Нажать кнопку 'Далее'")
    def click_next_button(self):
        self.click_element(OrderPageLocators.NEXT_BUTTON)

    @allure.step("Выбрать дату доставки")
    def fill_date(self, date):
        date_locator = (OrderPageLocators.DATE_OPTION[0], OrderPageLocators.DATE_OPTION[1].format(date=date)) 
        self.click_element(OrderPageLocators.DATE_INPUT)
        self.click_element(date_locator)

    @allure.step("Выбрать срок аренды")
    def fill_period(self, period):
        PERIOD_MAP = {
        "1": OrderPageLocators.PERIOD_ONE,
        "2": OrderPageLocators.PERIOD_TWO,
    }
        period_locator = PERIOD_MAP[period]
        self.click_element(OrderPageLocators.PERIOD_SELECTOR)
        self.click_element(period_locator)

    @allure.step("Выбрать цвет самоката")
    def fill_color(self, color):
        if color == "black":
            self.click_element(OrderPageLocators.COLOR_INPUT_BLACK)
        else:
            self.click_element(OrderPageLocators.COLOR_INPUT_GREY)

    @allure.step("Заполнить комментарий к заказу")
    def fill_comment(self, comment):
        self.input_text(OrderPageLocators.COMMENT_INPUT, comment)

    @allure.step("Нажать кнопку 'Заказать'")
    def click_submit_button(self):
        self.click_element(OrderPageLocators.SUBMIT_BUTTON)

    @allure.step("Нажать кнопку подтверждения заказа (Да)")
    def click_confirm_button(self):
        self.click_element(OrderPageLocators.CONFIRM_BUTTON)

    @allure.step("Проверить отображение сообщения об успешном оформлении заказа")
    def is_success_message_displayed(self):
        try:
            element = self.find_element(OrderPageLocators.SUCCESS_TITLE)
            return element.is_displayed()
        except:
            return False
    
    @allure.step("Нажать кнопку 'Посмотреть статус'")
    def click_view_button(self):
        self.click_element(OrderPageLocators.VIEW_BUTTON)    



        