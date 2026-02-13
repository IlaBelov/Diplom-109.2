"""Конфигурационный файл pytest с фикстурами."""
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from typing import Generator
import requests

from config.settings import Config
from pages.search_page import SearchPage


@pytest.fixture(scope="function")
def driver() -> Generator[webdriver.Chrome, None, None]:
    """
    Фикстура для создания WebDriver.

    Returns:
        WebDriver: Экземпляр Chrome WebDriver
    """
    chrome_options = Options()
    if Config.UI.HEADLESS:
        chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--disable-extensions")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument(
        "--disable-blink-features=AutomationControlled")
    chrome_options.add_experimental_option("excludeSwitches", [
        "enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=chrome_options
    )
    driver.implicitly_wait(Config.UI.IMPLICIT_WAIT)
    driver.set_page_load_timeout(Config.UI.PAGE_LOAD_TIMEOUT)
    driver.execute_script(
        "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
    )

    yield driver

    driver.quit()


@pytest.fixture(scope="function")
def search_page(driver) -> SearchPage:
    """
    Фикстура для создания страницы поиска.

    Args:
        driver: WebDriver instance

    Returns:
        SearchPage: Page Object страницы поиска
    """
    page = SearchPage(driver)
    page.open()
    return page


@pytest.fixture(scope="function")
def api_client() -> Generator[requests.Session, None, None]:
    """
    Фикстура для создания API клиента.

    Returns:
        requests.Session: Сессия для API запросов
    """
    session = requests.Session()
    session.headers.update(Config.API.HEADERS)

    # Добавляем куки для авторизации (если необходимо)
    cookies = {
        "gdpr": "0",
        "yandexuid": "6757461481710326539",
        "mobile": "no"
    }
    session.cookies.update(cookies)

    yield session
    session.close()
