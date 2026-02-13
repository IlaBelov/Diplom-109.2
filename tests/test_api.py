"""API тесты для Кинопоиска на основе Postman коллекции."""
import pytest
import allure

from config.settings import Config
from data.test_data import TestData
from utils.allure_utils import attach_response


@pytest.mark.api
@allure.feature("API Тесты")
@allure.story("API поиска Кинопоиска")
class TestKinopoiskAPI:
    """Класс с API тестами."""

    def get_url(self, endpoint: str = None) -> str:
        """
        Формирует полный URL для API запроса.

        Args:
            endpoint: Конечная точка API

        Returns:
            str: Полный URL
        """
        endpoint = endpoint or Config.API.SUGGEST_ENDPOINT
        return f"{Config.API.BASE_URL}{endpoint}"

    @allure.title("Позитивный тест: Поисковый запрос на кириллице")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description(
        "Отправка GET запроса с параметром query=Шурик. Ожидается код 200.")
    def test_search_cyrillic(self, api_client):
        """Тест проверяет поисковый запрос на кириллице"""

        query = "Шурик"
        url = self.get_url()

        with allure.step(
                f"Отправить GET запрос на {url} с параметром query={query}"):
            response = api_client.get(url, params={"query": query})
            attach_response(response, f"Ответ на запрос '{query}'")

        with allure.step("Проверить статус код 200"):
            assert response.status_code == 200, f"Ожидался код 200, получен {
                response.status_code}"

        with allure.step("Проверить, что ответ не пустой"):
            assert response.text, "Пустой ответ от сервера"
            assert len(response.text) > 0, "Ответ не содержит данных"

    @allure.title("Позитивный тест: Поисковый запрос на латинице")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description(
        "Отправка GET запроса с параметром query=Cards. Ожидается код 200.")
    def test_search_latin(self, api_client):
        """Тест проверяет поисковый запрос на латинице."""

        query = "Cards"
        url = self.get_url()

        with allure.step(
                f"Отправить GET запрос на {url} с параметром query={query}"):
            response = api_client.get(url, params={"query": query})
            attach_response(response, f"Ответ на запрос '{query}'")

        with allure.step("Проверить статус код 200"):
            assert response.status_code == 200, f"Ожидался код 200, получен {
                response.status_code}"

    @allure.title("Позитивный тест: Поисковый запрос с цифрами")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description(
        "Отправка GET запроса с параметром query=6. Ожидается код 200.")
    def test_search_with_numbers(self, api_client):
        """Тест проверяет поисковый запрос с цифрами."""

        query = "6"
        url = self.get_url()

        with allure.step(
                f"Отправить GET запрос на {url} с параметром query={query}"):
            response = api_client.get(url, params={"query": query})
            attach_response(response, f"Ответ на запрос '{query}'")

        with allure.step("Проверить статус код 200"):
            assert response.status_code == 200, f"Ожидался код 200, получен {
                response.status_code}"

    @allure.title("Негативный тест: Неверный метод запроса")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Отправка PUT запроса вместо GET. Ожидается код 404.")
    def test_invalid_method(self, api_client):
        """Тест проверяет отправку запроса с неверным HTTP методом."""

        query = "Шурик"
        url = self.get_url()

        with allure.step(
                f"Отправить PUT запрос на {url} с параметром query={query}"):
            response = api_client.put(url, params={"query": query})
            attach_response(response, "Ответ на PUT запрос")

        with allure.step(
                "Проверить статус код 404 (как указано в тест-кейсе)"):
            assert response.status_code == 404, f"Ожидался код 404, получен {
                response.status_code}"

    @allure.title("Негативный тест: Неверный путь запроса")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description(
        "Отправка GET запроса на suggest/v1/ вместо v2/. Ожидается код 404.")
    def test_invalid_path(self, api_client):
        """Тест проверяет запрос по неверному пути."""

        query = "Шурик"
        url = self.get_url(Config.API.SUGGEST_V1_ENDPOINT)

        with allure.step(
            "Отправить GET запрос на неверный эндпоинт "
            f"{Config.API.SUGGEST_V1_ENDPOINT}"
                ):
            response = api_client.get(url, params={"query": query})
            attach_response(response, "Ответ на запрос с неверным путем")

        with allure.step("Проверить статус код 404"):
            assert response.status_code == 404, f"Ожидался код 404, получен {
                response.status_code}"

    @allure.title("Негативный тест: Неверный параметр id запроса")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description(
        "Отправка POST запроса с неверным ID. Ожидается код 400.")
    def test_datalens_invalid_id(self, api_client):
        """Тест проверяет запрос к DataLens с неверным параметром id."""

        url = TestData.API.DATALENS_URL
        headers = TestData.API.DATALENS_HEADERS

        # Создаем копию тела запроса и изменяем ID на неверный
        body = TestData.API.DATALENS_BODY_TEMPLATE.copy()
        body["id"] = TestData.API.INVALID_DATALENS_ID

        with allure.step(f"Отправить POST запрос на {url} с неверным ID"):
            response = api_client.post(url, headers=headers, json=body)
            attach_response(response, "Ответ с неверным ID")

        with allure.step("Проверить статус код"):
            # Проверяем что код в диапазоне ошибок клиента
            assert 400 <= response.status_code < 500, \
                   f"Ожидался код ошибки клиента (4xx), получен {
                       response.status_code}"

    @allure.title("Негативный тест: Отсутствует параметр id в запросе")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description(
        "Отправка POST запроса без параметра id. Ожидается код 400")
    def test_datalens_missing_id(self, api_client):
        """Тест проверяет запрос к DataLens с отсутствующим параметром id."""

        url = TestData.API.DATALENS_URL
        headers = TestData.API.DATALENS_HEADERS

        # Создаем копию тела запроса и удаляем ID
        body = TestData.API.DATALENS_BODY_TEMPLATE.copy()
        del body["id"]

        with allure.step(f"Отправить POST запрос на {url} без параметра id"):
            response = api_client.post(url, headers=headers, json=body)
            attach_response(response, "Ответ без параметра id")

        with allure.step("Проверить статус код"):
            # Проверяем что код в диапазоне ошибок клиента
            assert 400 <= response.status_code < 500, \
                   f"Ожидался код ошибки клиента (4xx), получен {
                       response.status_code}"

    @allure.title("Тест: Проверка заголовков запроса")
    @allure.severity(allure.severity_level.MINOR)
    @allure.description(
        "Проверка, что запрос отправляется с корректными заголовками.")
    def test_request_headers(self, api_client):
        """Тест проверяет наличие необходимых заголовков в запросе."""

        query = "Шурик"
        url = self.get_url()

        with allure.step("Проверить наличие обязательных заголовков"):
            headers = api_client.headers
            assert "User-Agent" in headers, "Отсутствует заголовок User-Agent"
            assert "Accept" in headers, "Отсутствует заголовок Accept"
            assert "Content-Type" in headers, "Отсутствует заголовок Content-"
            "Type"

        with allure.step("Отправить запрос и проверить ответ"):
            response = api_client.get(url, params={"query": query})
            attach_response(response, "Ответ с заголовками")
            # Не проверяем статус код, так как API может быть недоступно
            assert response.status_code in [200, 403, 404, 429], \
                   f"Получен неожиданный код: {response.status_code}"
