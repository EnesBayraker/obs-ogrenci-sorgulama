"""Selenium yaşam döngüsü çatısı; henüz test metodu yoktur.

İlk tarayıcı testinizi bu sınıfa test_ ile başlayan bir metot olarak ekleyiniz.
Metot yalnızca self alır; pytest fixture parametresi eklemeyiniz.
Sunucuyu ayrı terminalde başlatınız. pytest sunucuyu kendiliğinden açmaz.
"""
import os
import unittest

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


@pytest.mark.browser
class StudentSearchFunctionalTests(unittest.TestCase):
    def setUp(self):
        options = webdriver.ChromeOptions()
        if os.environ.get("HEADLESS", "1") == "1":
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1280,900")
        options.add_argument("--disable-dev-shm-usage")
        if os.environ.get("CHROME_NO_SANDBOX") == "1":
            options.add_argument("--no-sandbox")
        if os.environ.get("CHROME_BINARY"):
            options.binary_location = os.environ["CHROME_BINARY"]
        service = (
            Service(executable_path=os.environ["CHROMEDRIVER"])
            if os.environ.get("CHROMEDRIVER")
            else Service()
        )
        self.browser = webdriver.Chrome(service=service, options=options)
        self.browser.set_page_load_timeout(10)
        self.wait = WebDriverWait(self.browser, 5)
        self.base_url = os.environ.get("BASE_URL", "http://127.0.0.1:8000")

    def tearDown(self):
        if hasattr(self, "browser"):
            self.browser.quit()

    def test_s1_initial_page_shows_form_and_guidance_without_result_card(self):
        self.browser.get(f"{self.base_url}/")

        heading = self.browser.find_element(By.TAG_NAME, "h1")
        assert heading.text.strip() == "Öğrenci Sorgulama"

        form = self.browser.find_element(By.TAG_NAME, "form")
        assert (form.get_attribute("method") or "get").lower() == "get"

        student_input = self.browser.find_element(By.ID, "student-no")
        assert student_input.get_attribute("name") == "student_no"
        assert student_input.get_attribute("type") == "text"
        assert student_input.get_attribute("required") is None

        search_button = self.browser.find_element(By.ID, "search-button")
        assert search_button.is_displayed()

        message = self.browser.find_element(By.ID, "search-message")
        assert message.text.strip() == "Öğrenci numarası giriniz."

        assert self.browser.find_elements(By.ID, "student-result") == []

    def test_s2_user_searches_20260001_and_sees_ada_deniz(self):
        # Kullanıcı ana sayfayı açar; yönlendirme mesajını görür, kart yoktur.
        self.browser.get(f"{self.base_url}/")
        message = self.browser.find_element(By.ID, "search-message")
        assert message.text.strip() == "Öğrenci numarası giriniz."
        assert self.browser.find_elements(By.ID, "student-result") == []

        # Numarasını yazar ve arama düğmesine tıklar.
        self.browser.find_element(By.ID, "student-no").send_keys("20260001")
        self.browser.find_element(By.ID, "search-button").click()

        # Sonuç kartı açılır; mesaj, numara ve ad doğru görünür.
        self.wait.until(
            lambda browser: browser.find_elements(By.ID, "student-result")
        )
        message = self.browser.find_element(By.ID, "search-message")
        assert message.text.strip() == "Öğrenci bulundu."
        result_card = self.browser.find_element(By.ID, "student-result")
        assert result_card.is_displayed()
        assert (
            self.browser.find_element(By.ID, "result-student-no").text.strip()
            == "20260001"
        )
        assert (
            self.browser.find_element(By.ID, "result-full-name").text.strip()
            == "Ada Deniz"
        )

    def test_s4_user_searches_unknown_student_and_sees_not_found_message(self):
        self.browser.get(f"{self.base_url}/")
        self.browser.find_element(By.ID, "student-no").send_keys("99999999")
        self.browser.find_element(By.ID, "search-button").click()

        self.wait.until(
            lambda browser: browser.find_element(By.ID, "search-message").text.strip()
            == "Öğrenci bulunamadı."
        )
        assert self.browser.find_element(By.ID, "search-message").text.strip() == "Öğrenci bulunamadı."
        assert len(self.browser.find_elements(By.ID, "student-result")) == 0

    def test_s7_sequential_searches_replace_and_remove_result(self):
        self.browser.get(f"{self.base_url}/")

        student_input = self.browser.find_element(By.ID, "student-no")
        student_input.clear()
        student_input.send_keys("20260001")
        self.browser.find_element(By.ID, "search-button").click()
        self.wait.until(EC.staleness_of(student_input))
        self.wait.until(
            lambda browser: browser.find_element(By.ID, "search-message").text
            == "Öğrenci bulundu."
        )
        assert self.browser.find_element(By.ID, "result-student-no").text == "20260001"
        assert self.browser.find_element(By.ID, "result-full-name").text == "Ada Deniz"

        student_input = self.browser.find_element(By.ID, "student-no")
        student_input.clear()
        student_input.send_keys("20260002")
        self.browser.find_element(By.ID, "search-button").click()
        self.wait.until(EC.staleness_of(student_input))
        self.wait.until(
            lambda browser: browser.find_element(By.ID, "result-student-no").text
            == "20260002"
        )
        assert self.browser.find_element(By.ID, "result-full-name").text == "Ege Kaya"
        assert "Ada Deniz" not in self.browser.page_source

        student_input = self.browser.find_element(By.ID, "student-no")
        student_input.clear()
        student_input.send_keys("99999999")
        self.browser.find_element(By.ID, "search-button").click()
        self.wait.until(EC.staleness_of(student_input))
        self.wait.until(
            lambda browser: browser.find_element(By.ID, "search-message").text
            == "Öğrenci bulunamadı."
        )
        assert len(self.browser.find_elements(By.ID, "student-result")) == 0

    def test_e1_searches_with_surrounding_and_only_spaces(self):
        self.browser.get(f"{self.base_url}/")

        student_input = self.browser.find_element(By.ID, "student-no")
        student_input.clear()
        student_input.send_keys("  20260001  ")
        self.browser.find_element(By.ID, "search-button").click()
        self.wait.until(EC.staleness_of(student_input))
        assert self.browser.find_element(By.ID, "search-message").text == "Öğrenci bulundu."
        assert self.browser.find_element(By.ID, "student-result").is_displayed()
        assert self.browser.find_element(By.ID, "result-student-no").text == "20260001"
        assert self.browser.find_element(By.ID, "result-full-name").text == "Ada Deniz"

        student_input = self.browser.find_element(By.ID, "student-no")
        student_input.clear()
        student_input.send_keys("   ")
        self.browser.find_element(By.ID, "search-button").click()
        self.wait.until(EC.staleness_of(student_input))
        assert self.browser.find_element(By.ID, "search-message").text == "Öğrenci numarası giriniz."
        assert len(self.browser.find_elements(By.ID, "student-result")) == 0
