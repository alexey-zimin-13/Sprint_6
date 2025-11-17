import pytest
from pages.main_page import MainPage
from data import EXPECTED_ANSWERS
import allure

class TestMainPage:

    @allure.title("Проверка текста ответа {question_num} в разделе 'Вопросы о важном'")
    @pytest.mark.parametrize("question_num", [0, 1, 2, 3, 4, 5, 6, 7])
    def test_faq_answer(self, driver, question_num):
        main_page = MainPage(driver)
        main_page.open_page()
        main_page.accept_cookie()
        
        main_page.click_faq_question(question_num)
        actual_text = main_page.get_answer_text(question_num)
        expected_text = EXPECTED_ANSWERS[question_num]
        
        assert actual_text == expected_text, (
            f"Ошибка в вопросе №{question_num}:\n"
            f"Ожидаемый текст: {expected_text}\n"
            f"Фактический текст: {actual_text}"  
        )



