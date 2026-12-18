import unittest
from selenium import webdriver
import time
from selenium.webdriver.common.by import By
# для работы с сохраненными файлами
import os
# для очистки папки с сохраненными файлами после теста
from selenium.webdriver.support.wait import WebDriverWait as wait
from selenium.webdriver.support import expected_conditions
import pdfminer
# классы для обработки русского текста в PDF
import io
from pdfminer.converter import TextConverter
from pdfminer.pdfinterp import PDFPageInterpreter
from pdfminer.pdfinterp import PDFResourceManager
from pdfminer.pdfpage import PDFPage


class PriceTestCase(unittest.TestCase):
    # savePath = "C:\\Users\\...\\Downloads\\"
    savePath = "/home/elenadebian/PythonTest_18082025/Day_5/Selenium_examples/work_example/"
    # подготовка к каждому тесту
    def setUp(self):
        # запуск Firefox при начале каждого теста
        # self.driver = webdriver.Firefox()
        options = webdriver.FirefoxOptions()

        # Папка для скачивания
        options.set_preference("browser.download.dir", self.savePath)
        options.set_preference("browser.download.folderList", 2)

        # Не показывать диалог сохранения PDF
        options.set_preference(
            "browser.helperApps.neverAsk.saveToDisk",
            "application/pdf"
        )

        # Отключить встроенный просмотрщик PDF
        options.set_preference("pdfjs.disabled", True)

        # Использовать заданную папку загрузок
        options.set_preference("browser.download.useDownloadDir", True)

        self.driver = webdriver.Firefox(options=options)

        self.driver.maximize_window()
        # Запоминаем вкладку со страницей ценников
        self.main_window = self.driver.current_window_handle    
        # открытие страницы при начале каждого теста
        self.page = self.driver.get(
            'https://service-online.su/forms/cenniki/'
        )

        # Ждём загрузки страницы
        wait(self.driver, 20).until(
            lambda driver: driver.execute_script(
                "return document.readyState"
            ) == "complete"
        )

        # Ищем кнопку закрытия popup
        close_buttons = self.driver.find_elements(
            By.CSS_SELECTOR,
            "button[aria-label='Close']"
        )

        if close_buttons:
            close_buttons[0].click()

        # # открытие окна авторизации
        elem = self.driver.find_element(By.ID, "enter")
        elem.click()
        time.sleep(3)

        # Переключаемся в iframe авторизации
        wait(self.driver, 15).until(
            expected_conditions.frame_to_be_available_and_switch_to_it(
                (By.CSS_SELECTOR, "iframe[src*='auth/login.php']")
            )
        )

        # Закрываем уведомление о cookie
        gdpr_button = wait(self.driver, 10).until(
            expected_conditions.presence_of_element_located(
                (By.CSS_SELECTOR, "button.gdpr-btn-accept")
            )
        )

        self.driver.execute_script(
            "arguments[0].click();", gdpr_button
        )

        # ввод логина и пароля
        elem = self.driver.find_element(By.NAME, "login")
        elem.send_keys("az0prolyn@heheee.com")
        elem = self.driver.find_element(By.NAME, "password")
        elem.send_keys("242NonUsAuh138w48")
        # Согласие на обработку персональных данных
        elem = self.driver.find_element(By.NAME, "soglasie")
        if not elem.is_selected():
            elem.click()

        # Принятие пользовательского соглашения
        elem = self.driver.find_element(By.NAME, "soglasie2")
        if not elem.is_selected():
            elem.click()
        # нажатие кнопки "Войти"
        elem = self.driver.find_element(By.NAME, "test_enter")
        elem.click()
        self.driver.switch_to.default_content()
    #    5 сек ожидания открытия окна
        time.sleep(5)
        # закрытие сообщения об успешном входе
        elem = self.driver.find_element(By.CSS_SELECTOR, "button[aria-label=Close]")
        elem.click()
        time.sleep(2)

    # окончание каждого теста
    def tearDown(self):
        try:
            # Возвращаемся на исходную вкладку с ценниками
            if self.main_window in self.driver.window_handles:
                self.driver.switch_to.window(self.main_window)

            # Проверяем, доступно ли меню
            menu = self.driver.find_elements(By.ID, "menu")

            if menu:
                # Выходим из аккаунта
                ul = menu[0]
                lis = ul.find_elements(By.TAG_NAME, "li")
                lis[-1].click()

                time.sleep(2)

        finally:
            # Закрываем все вкладки и браузер
            self.driver.quit()

    # тест на наличие ссылки "Личный кабинет" в меню
    def testAuthorization(self):
        elem = self.driver.find_element(By.ID, "menu")
        self.assertIn("Личный\nкабинет", elem.text)


# тест сохранения одного ценника на английском
    def testOnePrice(self):
        elem = self.driver.find_element(By.ID, "comp_name")
        elem.send_keys("Eurotorg")
        # английский формат даты год/месяц/день
        elem = self.driver.find_element(By.ID, "date")
        elem.clear()
        elem.send_keys("2025/08/20")

        # выбор российского рубля в выпадающем списке валют
        elem = self.driver.find_element(By.NAME, "currency_code")
        elem.click()
        time.sleep(2)
        options = elem.find_elements(By.TAG_NAME, "option")
        for option in options:
            if option.text == "₽ российский рубль":
                option.click()
                break

        elem = self.driver.find_element(By.NAME, "tovar_ed[]")
        elem.send_keys("kg")
        elem = self.driver.find_element(By.NAME, "tovar_country[]")
        elem.send_keys("RU")

        # таблица с товарами
        elem = self.driver.find_element(By.ID, "tab1")
        tbody = elem.find_element(By.TAG_NAME, "tbody")
        tr = tbody.find_element(By.TAG_NAME, "tr")
        # название товара
        td = tr.find_element(By.CLASS_NAME, "tovar_name")
        field = td.find_element(By.TAG_NAME, "textarea")
        field.send_keys("CandySouthern Night")
        # цена товара - английский формат с точкой
        td = tr.find_element(By.CLASS_NAME, "tovar_cena")
        field = td.find_element(By.TAG_NAME, "input")
        field.send_keys("10.55")

        # жмем ссылку "Скачать"

        for element_id in ("print_blank", "save_blank"):
            elem = self.driver.find_element(By.ID, element_id)

        # Запоминаем окна, которые были открыты до нажатия
        old_windows = self.driver.window_handles

        # Нажимаем кнопку «Печать»
        self.driver.find_element(By.ID, "print_blank").click()

        # Ждём открытия нового окна
        wait(self.driver, 15).until(
            lambda driver: len(driver.window_handles) > len(old_windows)
        )

        # Переключаемся на новое окно с PDF
        new_windows = [
            window for window in self.driver.window_handles
            if window not in old_windows
        ]

        self.driver.switch_to.window(new_windows[-1])

        # Ждём загрузки PDF
        wait(self.driver, 15).until(
            lambda driver: "/pdf/" in driver.current_url
        )

        # Находим кнопку скачивания в PDF-просмотрщике
        download_button = wait(self.driver, 15).until(
            expected_conditions.presence_of_element_located(
                (By.ID, "download")
            )
        )

        # Нажимаем кнопку
        download_button.click()

        time.sleep(5)


        # 5 сек ожидания
        # на случай, если Firefox спросит, сохранять файл
        time.sleep(5)


        # Ищем скачанный PDF-файл
        files = [
            filename for filename in os.listdir(self.savePath)
            if filename.startswith("cenniki_new") and filename.endswith(".pdf")
        ]

        self.assertTrue(files, "PDF-файл не найден")

        # Выбираем последний скачанный файл
        fullpath = os.path.join(
            self.savePath,
            max(files, key=lambda filename: os.path.getmtime(
                os.path.join(self.savePath, filename)
            ))
        )


        # Получаем текст из сохраненного PDF-файла
        with open(fullpath, 'rb') as fh:
            resource_manager = PDFResourceManager()
            fake_file_handle = io.StringIO()

            converter = TextConverter(resource_manager, fake_file_handle)
            page_interpreter = PDFPageInterpreter(resource_manager, converter)

            for page_obj in PDFPage.get_pages(
                fh, caching=True, check_extractable=True
            ):
                page_interpreter.process_page(page_obj)

            page = fake_file_handle.getvalue()

            converter.close()
            fake_file_handle.close()

        # Проверяем наличие введенных значений в тексте файла
        self.assertIn("Eurotorg", page)
        self.assertIn("2025/08/20", page)
        self.assertIn("kg", page)
        self.assertIn("RU", page)
        self.assertIn("CandySouthern Night", page)


    # тест сохранения одного ценника на русском

    # тест сохранения одного ценника на русском
    def testOnePriceRu(self):
        elem = self.driver.find_element(By.ID, "comp_name")
        elem.send_keys("ООО Евроторг")

        elem = self.driver.find_element(By.ID, "date")
        elem.clear()
        elem.send_keys("20.08.2025")

        # Выбор российского рубля
        elem = self.driver.find_element(By.NAME, "currency_code")
        elem.click()
        options = elem.find_elements(By.TAG_NAME, "option")

        for option in options:
            if option.text == "₽ российский рубль":
                option.click()
                break

        elem = self.driver.find_element(By.NAME, "tovar_ed[]")
        elem.send_keys("кг")

        elem = self.driver.find_element(By.NAME, "tovar_country[]")
        elem.send_keys("РФ")

        # Таблица с товарами
        elem = self.driver.find_element(By.ID, "tab1")
        tbody = elem.find_element(By.TAG_NAME, "tbody")
        tr = tbody.find_element(By.TAG_NAME, "tr")

        # Название товара
        td = tr.find_element(By.CLASS_NAME, "tovar_name")
        field = td.find_element(By.TAG_NAME, "textarea")
        field.send_keys("КонфетыЮжнаяночь")

        # Цена товара
        td = tr.find_element(By.CLASS_NAME, "tovar_cena")
        field = td.find_element(By.TAG_NAME, "input")
        field.clear()
        field.send_keys("10,55")
        # Запоминаем открытые окна
        old_windows = self.driver.window_handles

        # Нажимаем кнопку «Печать»
        self.driver.find_element(By.ID, "print_blank").click()

        # Ждём открытия нового окна
        wait(self.driver, 15).until(
            lambda driver: len(driver.window_handles) > len(old_windows)
        )

        # Переключаемся на окно с PDF
        new_windows = [
            window for window in self.driver.window_handles
            if window not in old_windows
        ]

        self.driver.switch_to.window(new_windows[-1])

        # Ждём загрузки PDF
        wait(self.driver, 15).until(
            lambda driver: "/pdf/" in driver.current_url
        )

        # Находим кнопку скачивания
        download_button = wait(self.driver, 15).until(
            expected_conditions.element_to_be_clickable(
                (By.ID, "download")
            )
        )

        # Скачиваем PDF
        download_button.click()
        time.sleep(5)

        # Ищем скачанный PDF-файл
        files = [
            filename for filename in os.listdir(self.savePath)
            if filename.startswith("cenniki_new")
            and filename.endswith(".pdf")
        ]

        self.assertTrue(files, "PDF-файл не найден")

        # Выбираем последний скачанный файл
        fullpath = os.path.join(
            self.savePath,
            max(
                files,
                key=lambda filename: os.path.getmtime(
                    os.path.join(self.savePath, filename)
                )
            )
        )


        # Получаем текст из PDF
        with open(fullpath, 'rb') as fh:
            resource_manager = PDFResourceManager()
            fake_file_handle = io.StringIO()

            converter = TextConverter(
                resource_manager,
                fake_file_handle
            )

            page_interpreter = PDFPageInterpreter(
                resource_manager,
                converter
            )

            for page_obj in PDFPage.get_pages(
                fh,
                caching=True,
                check_extractable=True
            ):
                page_interpreter.process_page(page_obj)

            page = fake_file_handle.getvalue()

            converter.close()
            fake_file_handle.close()

        # Проверяем содержимое PDF
        self.assertIn("ООО Евроторг", page)
        self.assertIn("20.08.2025", page)
        self.assertIn("кг", page)
        self.assertIn("РФ", page)
        self.assertIn("КонфетыЮжнаяночь", page)
        self.assertIn("10", page)
        self.assertIn("55", page)


if __name__ == '__main__':
    unittest.main()
