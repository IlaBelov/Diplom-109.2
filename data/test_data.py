"""Тестовые данные для UI и API тестов."""
from dataclasses import dataclass
from typing import List, Tuple, Dict, Any
from dataclasses import field


@dataclass
class APITestData:
    """Тестовые данные для API тестов на основе Postman коллекции."""

    VALID_QUERIES: List[Tuple[str, str]] = field(default_factory=lambda: [
        ("кириллица", "Шурик"),
        ("латиница", "Cards"),
        ("цифры", "6"),
        ("спецсимволы", "Шурик!"),
        ("смешанный запрос", "Иван Васильевич")
    ])

    INVALID_METHOD: Tuple[str, str] = ("PUT", "Шурик")
    INVALID_PATH: Tuple[str, str, str] = ("GET", "suggest/v1/", "Шурик")

    DATALENS_URL: str = "https://datalens.yandex/charts/api/run"
    DATALENS_HEADERS: Dict[str, str] = field(default_factory=lambda: {
        "accept": "application/json, text/plain, */*",
        "accept-language": "ru",
        "content-type": "application/json",
        "origin": "https://datalens.yandex",
        "x-dl-component": "ui",
        "x-dl-display-mode": "embedded"
    })

    VALID_DATALENS_ID: str = "vwlqd2afsifoq"

    INVALID_DATALENS_ID: str = "vwlqd2afsifog"

    DATALENS_BODY_TEMPLATE: Dict[str, Any] = field(default_factory=lambda: {
        "id": "vwlqd2afsifoq",
        "params": {
            "f3d80b92-5f21-40fa-b8d8-7255e038d045": "1514",
            "c8e5e20f-9329-4545-8550-b096c5b41d16": "producer"
        },
        "responseOptions": {
            "includeConfig": True,
            "includeLogs": False
        }
    })


@dataclass
class UITestData:
    """Тестовые данные для UI тестов."""

    SEARCH_QUERIES: List[Tuple[str, str]] = field(default_factory=lambda: [
        ("фильм на кириллице", "Иван Васильевич меняет профессию"),
        ("актер на латинице", "Leonardo DiCaprio"),
        ("фильм с цифрами", "007: Спектр"),
        ("спецсимволы", "Джентльмены удачи!"),
        ("сериал", "Друзья")
    ])

    EXPECTED_MOVIES: Dict[str, str] = field(default_factory=lambda: {
        "Иван Васильевич меняет профессию": "Иван Васильевич меняет профессию",
        "Leonardo DiCaprio": "ДиКаприо",
        "007: Спектр": "007: Спектр",
        "Друзья": "Друзья"
    })


class TestData:
    """Главный класс с тестовыми данными."""

    API = APITestData()
    UI = UITestData()
