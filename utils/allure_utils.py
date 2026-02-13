"""Утилиты для работы с Allure отчетами."""
import allure
from typing import Callable, Any
from functools import wraps


def allure_step(step_name: str = None) -> Callable:
    """
    Декоратор для добавления шагов в Allure отчет.

    Args:
        step_name: Название шага (если None, используется имя функции)

    Returns:
        Callable: Декорированная функция
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            name = step_name or func.__name__.replace('_', ' ').capitalize()
            with allure.step(name):
                return func(*args, **kwargs)
        return wrapper
    return decorator


def attach_screenshot(driver, name: str = "Скриншот"):
    """
    Прикрепляет скриншот к Allure отчету.

    Args:
        driver: WebDriver instance
        name: Название скриншота
    """
    try:
        screenshot = driver.get_screenshot_as_png()
        allure.attach(
            screenshot, name=name, attachment_type=allure.attachment_type.PNG)
    except Exception as e:
        allure.attach(
            str(e), name="Ошибка создания скриншота",
            attachment_type=allure.attachment_type.TEXT)


def attach_response(response, name: str = "API Response"):
    """
    Прикрепляет API ответ к Allure отчету.

    Args:
        response: Response object
        name: Название вложения
    """
    try:
        allure.attach(
            f"Status: {response.status_code}\nHeaders: {dict(
                response.headers)}\nBody: {response.text[:1000]}...",
            name=name,
            attachment_type=allure.attachment_type.TEXT
        )
    except Exception as e:
        allure.attach(str(e), name="Ошибка обработки ответа",
                      attachment_type=allure.attachment_type.TEXT)
