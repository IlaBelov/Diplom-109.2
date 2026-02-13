"""Page Object для страницы поиска Кинопоиска."""
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from typing import List
from selenium.common.exceptions import NoSuchElementException

from config.settings import Config
from utils.allure_utils import allure_step, attach_screenshot


class SearchPage:
    """Page Object класс для страницы поиска."""

    # Локаторы
    SEARCH_INPUT = (By.CSS_SELECTOR, "input[placeholder*='Фильмы']")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    SEARCH_ICON = (By.CSS_SELECTOR, "div[aria-label='Поиск']")
    SUGGESTIONS_DROPDOWN = (By.CSS_SELECTOR, "div[class*='suggest']")
    SUGGESTION_ITEMS = (By.CSS_SELECTOR, "div[class*='suggest-item']")
    FILTER_BUTTON = (By.CSS_SELECTOR, "a[href*='advanced']")
    SEARCH_RESULTS = (By.CSS_SELECTOR, "div[class*='search_results']")
    MOVIE_CARD = (By.CSS_SELECTOR, "div[class*='movie_card']")
    MOVIE_TITLE = (By.CSS_SELECTOR, "span[class*='title']")
    PERSON_NAME = (By.CSS_SELECTOR, "a[class*='person']")
    ACTORS_BUTTON = (By.CSS_SELECTOR, "button[data-type='actors']")
    TRAILER_BUTTON = (By.CSS_SELECTOR, "button[data-type='trailer']")
    FRAMES_BUTTON = (By.CSS_SELECTOR, "button[data-type='frames']")

    def __init__(self, driver: WebDriver):
        """
        Инициализация страницы поиска.

        Args:
            driver: WebDriver instance
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.UI.IMPLICIT_WAIT)

    @allure_step("Открыть главную страницу")
    def open(self) -> None:
        """Открывает главную страницу Кинопоиска."""
        self.driver.get(Config.UI.MAIN_PAGE_URL)
        attach_screenshot(self.driver, "Главная страница")

    @allure_step("Проверить отображение поля поиска")
    def is_search_input_displayed(self) -> bool:
        """
        Проверяет, отображается ли поле поиска.

        Returns:
            bool: True если поле отображается, иначе False
        """
        try:
            element = self.wait.until(
                EC.presence_of_element_located(self.SEARCH_INPUT)
            )
            return element.is_displayed()
        except TimeoutException:
            return False

    @allure_step("Проверить доступность поля поиска")
    def is_search_input_enabled(self) -> bool:
        """
        Проверяет, доступно ли поле поиска для взаимодействия.

        Returns:
            bool: True если поле доступно, иначе False
        """
        element = self.driver.find_element(*self.SEARCH_INPUT)
        return element.is_enabled()

    @allure_step("Ввести поисковый запрос")
    def enter_search_query(self, query: str) -> None:
        """
        Вводит текст в поле поиска.

        Args:
            query: Поисковый запрос
        """
        element = self.driver.find_element(*self.SEARCH_INPUT)
        element.clear()
        element.send_keys(query)
        attach_screenshot(self.driver, f"Введен запрос: {query}")

    @allure_step("Выполнить поиск по Enter")
    def press_enter(self) -> None:
        """Нажимает Enter в поле поиска."""
        element = self.driver.find_element(*self.SEARCH_INPUT)
        element.send_keys(Keys.RETURN)

    @allure_step("Выполнить поиск по клику на лупу")
    def click_search_button(self) -> None:
        """Кликает по иконке поиска (лупе)."""
        button = self.wait.until(
            EC.element_to_be_clickable(self.SEARCH_BUTTON)
        )
        button.click()

    @allure_step("Нажать Escape")
    def press_escape(self) -> None:
        """Нажимает клавишу Escape для снятия фокуса."""
        element = self.driver.find_element(*self.SEARCH_INPUT)
        element.send_keys(Keys.ESCAPE)

    @allure_step("Проверить наличие подсказок")
    def has_suggestions(self) -> bool:
        """
        Проверяет, появились ли подсказки после ввода.

        Returns:
            bool: True если подсказки отображаются, иначе False
        """
        try:
            dropdown = self.wait.until(
                EC.visibility_of_element_located(self.SUGGESTIONS_DROPDOWN)
            )
            suggestions = dropdown.find_elements(*self.SUGGESTION_ITEMS)
            return len(suggestions) > 0
        except TimeoutException:
            return False

    @allure_step("Получить текст подсказок")
    def get_suggestions_text(self) -> List[str]:
        """
        Получает текст всех подсказок.

        Returns:
            List[str]: Список текстов подсказок
        """
        try:
            dropdown = self.wait.until(
                EC.visibility_of_element_located(self.SUGGESTIONS_DROPDOWN)
            )
            suggestions = dropdown.find_elements(*self.SUGGESTION_ITEMS)
            return [s.text for s in suggestions]
        except TimeoutException:
            return []

    @allure_step("Кликнуть по подсказке")
    def click_suggestion(self, index: int = 0) -> None:
        """
        Кликает по подсказке с указанным индексом.

        Args:
            index: Индекс подсказки (по умолчанию 0)
        """
        dropdown = self.wait.until(
            EC.visibility_of_element_located(self.SUGGESTIONS_DROPDOWN)
        )
        suggestions = dropdown.find_elements(*self.SUGGESTION_ITEMS)
        if suggestions and len(suggestions) > index:
            suggestions[index].click()

    @allure_step("Проверить результат поиска")
    def has_search_results(self) -> bool:
        """
        Проверяет, появились ли результаты поиска.

        Returns:
            bool: True если результаты отображаются, иначе False
        """
        try:
            self.wait.until(
                EC.presence_of_element_located(self.SEARCH_RESULTS)
            )
            return True
        except TimeoutException:
            return False

    @allure_step("Обновить страницу")
    def refresh_page(self) -> None:
        """Обновляет текущую страницу."""
        self.driver.refresh()

    @allure_step("Кликнуть по постеру фильма")
    def click_movie_poster(self, index: int = 0) -> None:
        """
        Кликает по постеру фильма.

        Args:
            index: Индекс фильма в результатах поиска
        """
        movies = self.driver.find_elements(*self.MOVIE_CARD)
        if movies and len(movies) > index:
            poster = movies[index].find_element(By.CSS_SELECTOR, "img")
            poster.click()

    @allure_step("Кликнуть по названию фильма")
    def click_movie_title(self, index: int = 0) -> None:
        """
        Кликает по названию фильма.

        Args:
            index: Индекс фильма в результатах поиска
        """
        titles = self.driver.find_elements(*self.MOVIE_TITLE)
        if titles and len(titles) > index:
            titles[index].click()

    @allure_step("Кликнуть по имени актера")
    def click_actor_name(self, index: int = 0) -> None:
        """
        Кликает по имени актера.

        Args:
            index: Индекс актера
        """
        actors = self.driver.find_elements(*self.PERSON_NAME)
        if actors and len(actors) > index:
            actors[index].click()

    @allure_step("Проверить наличие кнопки трейлера")
    def is_trailer_button_active(self) -> bool:
        """
        Проверяет, активна ли кнопка трейлера.

        Returns:
            bool: True если кнопка активна, иначе False
        """
        try:
            button = self.driver.find_element(*self.TRAILER_BUTTON)
            return button.is_enabled()
        except NoSuchElementException:
            return False
