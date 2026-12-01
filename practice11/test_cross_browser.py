import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture(params=[
    "chrome",
    "firefox",
    "chrome_window",
    "chrome_small"
])
def driver(request):
    if request.param == "firefox":
        driver = webdriver.Firefox()
        driver.set_window_size(1920, 1080)

    else:
        options = webdriver.ChromeOptions()
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

        if request.param == "chrome":
            options.add_argument("--headless=new")
            options.add_argument("--window-size=1920,1080")

        elif request.param == "chrome_window":
            options.add_argument("--window-size=1920,1080")

        elif request.param == "chrome_small":
            options.add_argument("--headless=new")
            options.add_argument("--window-size=800,600")

        driver = webdriver.Chrome(options=options)

    yield driver
    driver.quit()


def test_login_all_browsers(driver):
    wait = WebDriverWait(driver, 10)

    driver.get("https://www.saucedemo.com/")

    wait.until(EC.visibility_of_element_located(
        (By.ID, "user-name")
    )).send_keys("standard_user")

    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    wait.until(EC.url_contains("inventory"))

    assert "inventory" in driver.current_url
    
    print("Браузер:", driver.name)
    print("Размер окна:", driver.get_window_size())

    footer = driver.find_element(By.CLASS_NAME, "footer")

    print("Элемент отображается:", footer.is_displayed())

    visible = driver.execute_script(
        "return arguments[0].getBoundingClientRect().top "
        "< window.innerHeight",
        footer
    )

    print("Нижняя часть страницы достигла области экрана:", visible)