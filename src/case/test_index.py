import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver import ChromeService
from selenium.webdriver.common.by import By



class TestIndex:
    def test_search(self):
        """
            test search
        """
        service = ChromeService(executable_path=r"driver\chromedriver.exe")
        options = Options()
        options.add_argument("--log-level=3")  # 禁用日志
        options.add_argument("--window-position=-2000,0")
        options.add_experimental_option('excludeSwitches', ['enable-automation'])  # 禁用自动化测试信息
        driver = webdriver.Chrome(service=service, options=options)
        driver.maximize_window()
        driver.get("http://www.xxx.xxx:8080/uitest/")

        driver.find_element(By.ID, "search-input").send_keys("遥遥领先")
        driver.find_element(By.ID, "ai-topsearch").click()

        driver.implicitly_wait(10)
        result = driver.find_element(By.XPATH, "//p[@class='am-margin-top-sm']").text
        assert result == "没有相关数据"
        time.sleep(10)
        driver.delete_all_cookies()
        driver.refresh()

