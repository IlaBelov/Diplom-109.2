"""Настройки окружения и конфигурации."""
from dataclasses import dataclass
from typing import Dict
from dataclasses import field


@dataclass
class APIConfig:
    """Конфигурация API тестов."""

    # API Кинопоиска
    BASE_URL: str = "https://www.kinopoisk.ru/api/"
    SUGGEST_ENDPOINT: str = "suggest/v2/"
    SUGGEST_V1_ENDPOINT: str = "suggest/v1/"
    TIMEOUT: int = 30
    HEADERS: Dict[str, str] = field(default_factory=lambda: {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/"
        "537.36 (KHTML, like Gecko) Chrome/138.0.0.0 YaBrowser/"
        "25.8.0.0 Safari/537.36",
        "Accept": "application/json",
        "Accept-Language": "ru,en;q=0.9",
        "Content-Type": "application/json",
        "X-Requested-With": "XMLHttpRequest",
        "sec-ch-ua": '"Not)A;Brand";v="8", "Chromium";v="138", "YaBrowser";'
        'v="25.8", "Yowser";v="2.5"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"'
    })


@dataclass
class UIConfig:
    """Конфигурация UI тестов."""

    BASE_URL: str = "https://www.kinopoisk.ru"
    MAIN_PAGE_URL: str = "https://www.kinopoisk.ru"
    IMPLICIT_WAIT: int = 10
    PAGE_LOAD_TIMEOUT: int = 30
    BROWSER: str = "chrome"
    HEADLESS: bool = False


class Config:
    """Главный класс конфигурации."""

    API = APIConfig()
    UI = UIConfig()
