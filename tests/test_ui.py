"""UI тесты для сайта Кинопоиск."""
import pytest
import allure

# from pages.search_page import SearchPage
from data.test_data import TestData
from utils.allure_utils import attach_screenshot


@pytest.mark.ui
@allure.feature("UI Тесты")
@allure.story("Поиск на Кинопоиске")
class TestKinopoiskSearch:
    """Класс с UI тестами поиска на Кинопоиске."""

    @allure.title("Проверка отображения и доступности поля поиска")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_search_input_displayed_and_enabled(self, search_page):
        """Тест проверяет, что поле поиска отображается и доступно для ввода"""

        with allure.step("Проверить отображение поля поиска"):
            assert search_page.is_search_input_displayed(
            ), "Поле поиска не отображается"

        with allure.step("Проверить доступность поля поиска"):
            assert search_page.is_search_input_enabled(
            ), "Поле поиска недоступно"

    @allure.title("Поиск существующего фильма на кириллице")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_search_movie_cyrillic(self, search_page):
        """Тест проверяет поиск фильма с названием на кириллице."""

        query = TestData.UI.SEARCH_QUERIES[0][1]

        with allure.step(f"Ввести поисковый запрос '{query}'"):
            search_page.enter_search_query(query)

        with allure.step("Выполнить поиск (нажать Enter)"):
            search_page.press_enter()

        with allure.step("Проверить наличие результатов"):
            assert search_page.has_search_results(
            ), "Результаты поиска не отображаются"
            attach_screenshot(search_page.driver, "Результаты поиска")

    @allure.title("Поиск актера на латинице")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_search_actor_latin(self, search_page):
        """Тест проверяет поиск актера с именем на латинице."""

        query = TestData.UI.SEARCH_QUERIES[1][1]

        with allure.step(f"Ввести поисковый запрос '{query}'"):
            search_page.enter_search_query(query)

        with allure.step("Выполнить поиск (нажать Enter)"):
            search_page.press_enter()

        with allure.step("Проверить наличие результатов"):
            assert search_page.has_search_results(
            ), "Результаты поиска не отображаются"
            attach_screenshot(search_page.driver, "Результаты поиска")

    @allure.title("Поиск фильма с цифрами в названии")
    @allure.severity(allure.severity_level.NORMAL)
    def test_search_movie_with_numbers(self, search_page):
        """Тест проверяет поиск фильма с цифрами в названии."""

        query = TestData.UI.SEARCH_QUERIES[2][1]

        with allure.step(f"Ввести поисковый запрос '{query}'"):
            search_page.enter_search_query(query)

        with allure.step("Выполнить поиск (нажать Enter)"):
            search_page.press_enter()

        with allure.step("Проверить наличие результатов"):
            assert search_page.has_search_results(
            ), "Результаты поиска не отображаются"
            attach_screenshot(search_page.driver, "Результаты поиска")

    @allure.title("Поиск выполняется при клике на иконку лупы")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_search_by_click(self, search_page):
        """Тест проверяет, что поиск выполняется при клике на иконку лупы."""

        query = "Друзья"

        with allure.step(f"Ввести поисковый запрос '{query}'"):
            search_page.enter_search_query(query)

        with allure.step("Кликнуть на иконку лупы"):
            search_page.click_search_button()

        with allure.step("Проверить наличие результатов"):
            assert search_page.has_search_results(
            ), "Результаты поиска не отображаются"
            attach_screenshot(search_page.driver, "Результаты поиска")

    @allure.title("Выпадающий список с подсказками появляется после ввода")
    @allure.severity(allure.severity_level.NORMAL)
    def test_suggestions_appear_after_input(self, search_page):
        """Тест проверяет появление подсказок после ввода 1 символа."""

        with allure.step("Ввести 1 символ 'И'"):
            search_page.enter_search_query("И")

        with allure.step("Проверить появление подсказок"):
            assert search_page.has_suggestions(
            ), "Подсказки не появились после ввода символа"
            attach_screenshot(search_page.driver, "Подсказки поиска")

    @allure.title("Обновление страницы сохраняет результаты поиска")
    @allure.severity(allure.severity_level.NORMAL)
    def test_refresh_keeps_results(self, search_page):
        """Тест проверяет, что после обновления страницы
          результаты поиска сохраняются."""

        query = "Титаник"

        with allure.step(f"Выполнить поиск запроса '{query}'"):
            search_page.enter_search_query(query)
            search_page.press_enter()

        with allure.step("Дождаться результатов"):
            assert search_page.has_search_results(
            ), "Результаты поиска не отображаются"

        with allure.step("Обновить страницу"):
            search_page.refresh_page()

        with allure.step("Проверить, что результаты все еще отображаются"):
            assert search_page.has_search_results(
            ), "Результаты поиска исчезли после обновления"
            attach_screenshot(
                search_page.driver, "Результаты после обновления")

    @allure.title("Клик по названию фильма открывает страницу фильма")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_click_movie_title_opens_movie_page(self, search_page):
        """Тест проверяет, что клик по названию
          фильма открывает страницу фильма."""

        query = "Аватар"

        with allure.step(f"Выполнить поиск запроса '{query}'"):
            search_page.enter_search_query(query)
            search_page.press_enter()

        with allure.step("Дождаться результатов"):
            assert search_page.has_search_results(
            ), "Результаты поиска не отображаются"

        with allure.step("Кликнуть по названию фильма"):
            current_url = search_page.driver.current_url
            search_page.click_movie_title()

        with allure.step("Проверить, что URL изменился"):
            assert search_page.driver.current_url != current_url, (
                "URL не изменился после клика"
                )
            assert any(x in search_page.driver.current_url.lower(
            ) for x in ["film", "movie", "title", "id"]), "Не произошло "
            "перенаправление на страницу фильма"
            attach_screenshot(search_page.driver, "Страница фильма")
