# Файл: test_mock.py
import pytest
import requests
from unittest.mock import Mock, patch, MagicMock
from datetime import datetime
from calc_external import (
    calculate_with_logging,
    calculate_with_currency,
    get_currency_rate,
    get_current_timestamp
)


class TestMock:
    """Тесты с использованием mock-объектов"""

    # === Тест 1: Mock для времени ===

    @patch('calc_external.get_current_timestamp')
    def test_calculate_with_logging_mock_time(self, mock_time):
        """Тест: логирование с моком времени"""
        # Настраиваем mock возвращать фиксированное время
        mock_time.return_value = "2024-01-01 12:00:00"

        result = calculate_with_logging(5, 3, '+')

        assert result == 8
        mock_time.assert_called_once()  # Проверяем, что функция вызвана 1 раз

    # === Тест 2: Mock для API запроса ===

    @patch('calc_external.requests.get')
    def test_get_currency_rate_mock(self, mock_get):
        """Тест: получение курса валют с моком API"""
        # Настраиваем mock ответ
        mock_response = Mock()
        mock_response.json.return_value = {
            "rates": {"USD": 1.5}
        }
        mock_get.return_value = mock_response

        rate = get_currency_rate()

        assert rate == 1.5
        mock_get.assert_called_once_with("https://api.exchangerate.com/latest")

    # === Тест 3: Mock для расчёта с валютой ===

    @patch('calc_external.get_currency_rate')
    def test_calculate_with_currency_mock(self, mock_rate):
        """Тест: расчёт с конвертацией валюты"""
        mock_rate.return_value = 2.0

        result = calculate_with_currency(10, 5)

        assert result == 30.0  # (10 + 5) * 2.0
        mock_rate.assert_called_once()

    # === Тест 4: Mock с исключением ===

    @patch('calc_external.requests.get')
    def test_get_currency_rate_api_error(self, mock_get):
        """Тест: обработка ошибки API"""
        mock_get.side_effect = requests.exceptions.ConnectionError("Network error")

        with pytest.raises(requests.exceptions.ConnectionError):
            get_currency_rate()

    # === Тест 5: Mock для нескольких вызовов ===

    @patch('calc_external.get_current_timestamp')
    def test_multiple_calls_mock(self, mock_time):
        """Тест: mock с разными значениями для разных вызовов"""
        mock_time.side_effect = [
            "2024-01-01 10:00:00",
            "2024-01-01 11:00:00",
            "2024-01-01 12:00:00"
        ]

        calculate_with_logging(1, 1, '+')
        calculate_with_logging(2, 2, '+')
        calculate_with_logging(3, 3, '+')

        assert mock_time.call_count == 3

    # === Тест 6: Mock объект с атрибутами ===

    def test_mock_object_attributes(self):
        """Тест: создание mock объекта с атрибутами"""
        mock_obj = Mock()
        mock_obj.name = "Test Mock"
        mock_obj.value = 42
        mock_obj.method.return_value = "Mocked result"

        assert mock_obj.name == "Test Mock"
        assert mock_obj.value == 42
        assert mock_obj.method() == "Mocked result"
        mock_obj.method.assert_called_once()

    # === Тест 7: MagicMock для более сложного поведения ===

    def test_magic_mock(self):
        """Тест: MagicMock поддерживает больше магических методов"""
        mock = MagicMock()
        mock.__str__.return_value = "Custom String"
        mock.__len__.return_value = 5
        mock.__getitem__.return_value = "Item"

        assert str(mock) == "Custom String"
        assert len(mock) == 5
        assert mock[0] == "Item"

    # === Тест 8: Patch для метода класса ===

    @patch('calc_external.add')
    def test_patch_internal_function(self, mock_add):
        """Тест: patch внутренней функции"""
        mock_add.return_value = 100

        result = calculate_with_logging(5, 3, '+')

        assert result == 100
        mock_add.assert_called_once_with(5, 3)

    # === Тест 9: Context manager для patch ===

    def test_patch_context_manager(self):
        """Тест: использование patch как контекстного менеджера"""
        with patch('calc_external.get_currency_rate', return_value=3.0):
            result = calculate_with_currency(10, 10)
            assert result == 60.0  # (10 + 10) * 3.0

    # === Тест 10: Проверка аргументов вызова ===

    @patch('calc_external.get_current_timestamp')
    def test_mock_call_args(self, mock_time):
        """Тест: проверка аргументов вызова mock"""
        mock_time.return_value = "2024-01-01 00:00:00"

        calculate_with_logging(10, 20, '+')

        # Проверяем, что mock был вызван
        assert mock_time.called
        # Проверяем, сколько раз
        assert mock_time.call_count == 1
        # Проверяем аргументы (в данном случае их нет)
        mock_time.assert_called_with()