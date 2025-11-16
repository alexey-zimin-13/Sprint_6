from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators
from selenium.webdriver.common.by import By

class OrderPage(BasePage):

    def fill_name(self, name):
        self.input_text(OrderPageLocators.NAME_INPUT, name)

    def fill_lastname(self, lastname):
        self.input_text(OrderPageLocators.LAST_NAME_INPUT, lastname)

    def fill_address(self, address):
        self.input_text(OrderPageLocators.ADDRESS_INPUT, address)

    def fill_metro(self, metro):
        metro_locator = (By.XPATH, f"//div[contains(@class, 'Order_Text__2broi') and text()='{metro}']/parent::button/parent::li")
        self.click_element(OrderPageLocators.METRO_SELECTOR)
        self.click_element(metro_locator)

    def fill_phone(self, phone):
        self.input_text(OrderPageLocators.PHONE_INPUT, phone)

    def click_next_button(self):
        self.click_element(OrderPageLocators.NEXT_BUTTON)

    def fill_date(self, date):
        date_locator = (By.XPATH,  f"//div[text()='{date}']")
        self.click_element(OrderPageLocators.DATE_INPUT)
        self.click_element(date_locator)

    def fill_period(self, period):
        PERIOD_MAP = {
        "1": OrderPageLocators.PERIOD_ONE,
        "2": OrderPageLocators.PERIOD_TWO,
    }
        period_locator = PERIOD_MAP[period]
        self.click_element(OrderPageLocators.PERIOD_SELECTOR)
        self.click_element(period_locator)

    def fill_color(self, color):
        if color == "black":
            self.click_element(OrderPageLocators.COLOR_INPUT_BLACK)
        else:
            self.click_element(OrderPageLocators.COLOR_INPUT_GREY)

    def fill_comment(self, comment):
        self.input_text(OrderPageLocators.COMMENT_INPUT, comment)

    def click_submit_button(self):
        self.click_element(OrderPageLocators.SUBMIT_BUTTON)

    def click_confirm_button(self):
        self.click_element(OrderPageLocators.CONFIRM_BUTTON)

    def is_success_message_displayed(self):
        try:
            element = self.find_element(OrderPageLocators.SUCCESS_TITLE)
            return element.is_displayed()
        except:
            return False
        
    def click_view_button(self):
        self.click_element(OrderPageLocators.VIEW_BUTTON)    

    def click_samokat_button(self):
        self.click_element(OrderPageLocators.SCOOTER_LOGO)  

        