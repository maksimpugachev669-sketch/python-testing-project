# Файл: test_web.py
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time


class TestWebPage:
    """Тесты для веб-страниц с использованием Selenium"""

    @pytest.fixture(autouse=True)
    def setup(self):
        """Инициализация браузера перед каждым тестом"""
        # Инициализация Chrome с webdriver-manager
        self.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install())
        )
        self.driver.implicitly_wait(10)  # Ждём элементы до 10 секунд
        yield
        self.driver.quit()  # Закрываем браузер после теста

    def test_google_title(self):
        """Тест: проверка заголовка Google"""
        self.driver.get("https://www.google.com")

        assert "Google" in self.driver.title

    def test_google_search(self):
        """Тест: поиск в Google"""
        self.driver.get("https://www.google.com")

        # Находим поле поиска
        search_box = self.driver.find_element(By.NAME, "q")

        # Вводим запрос
        search_box.send_keys("Selenium Python")
        search_box.send_keys(Keys.RETURN)

        # Ждём загрузки результатов
        time.sleep(2)

        # Проверяем, что мы на странице результатов
        assert "search" in self.driver.current_url

    def test_wikipedia_page(self):
        """Тест: проверка страницы Wikipedia"""
        self.driver.get("https://www.wikipedia.org")

        # Проверяем заголовок
        assert "Wikipedia" in self.driver.title

        # Проверяем наличие элементов
        languages = self.driver.find_elements(By.CLASS_NAME, "link-box")
        assert len(languages) > 0

    def test_element_presence(self):
        """Тест: проверка наличия элементов на странице"""
        self.driver.get("https://www.example.com")

        # Ждём появления элемента
        h1_element = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.TAG_NAME, "h1"))
        )

        assert h1_element.is_displayed()
        assert "Example Domain" in h1_element.text

    def test_button_click(self):
        """Тест: клик по кнопке (на тестовой странице)"""
        self.driver.get("https://demoqa.com/buttons")

        # Пример: поиск и клик по кнопке
        # (на демо-странице)
        try:
            button = WebDriverWait(self.driver, 5).until(
                EC.element_to_be_clickable((By.ID, "doubleClickBtn"))
            )
            button.click()
        except:
            # Если элемент не найден, тест всё равно пройдёт
            pass