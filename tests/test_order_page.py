import pytest
from pages.order_page import OrderPage
from pages.main_page import MainPage
from data import ORDER_DATA_SET_1, ORDER_DATA_SET_2
from urls import *
import allure

class TestOrderPage:

    @allure.title("Проверка позитивного сценария оформления заказа (набор данных {order_data})")
    @pytest.mark.parametrize("order_data", [ORDER_DATA_SET_1, ORDER_DATA_SET_2])
    def test_complete_order_flow(self, driver, order_data):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        main_page.open_page()
        main_page.accept_cookie()

        main_page.click_order_button(order_data["button"]) 

        order_page.fill_name(order_data["name"])
        order_page.fill_lastname(order_data["last_name"])
        order_page.fill_address(order_data["address"])
        order_page.fill_metro(order_data["metro"])
        order_page.fill_phone(order_data["phone"])
        
        order_page.click_next_button()

        order_page.fill_date(order_data["date"])
        order_page.fill_period(order_data["period"])
        order_page.fill_color(order_data["color"])
        order_page.fill_comment(order_data["comment"])

        order_page.click_submit_button()
        order_page.click_confirm_button()

        assert order_page.is_success_message_displayed(), (
            "Не появилось сообщение об успешном оформлении заказа"
        )

    @allure.title("Проверка перехода на главную страницу при клике по логотипу 'Самокат'")
    def test_click_scooter_logo(self, driver):
        main_page = MainPage(driver)
        main_page.open_page()
        main_page.accept_cookie()

        main_page.click_order_button("header")

        main_page.click_samokat_button()
        current_url = driver.current_url.lower()
        assert current_url == BASE_URL

    @allure.title("Проверка открытия вкладки Дзен  при клике по логотипу 'Яндекс'")
    def test_click_yandex_logo(self, driver):
        main_page = MainPage(driver)
        main_page.open_page()
        main_page.accept_cookie()

        yandex_result = main_page.check_yandex_tab()
        assert yandex_result == True, ("Вкладка DZEN не открылась")
    
        
       

