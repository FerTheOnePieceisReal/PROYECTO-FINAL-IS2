
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



def test_login_campos_visibles(driver):
    driver.get("http://127.0.0.1:5000/auth/login")

    usuario = driver.find_element(By.ID, "username")
    contrasena = driver.find_element(By.ID, "password")
    boton = driver.find_element(By.ID, "submit")

    assert usuario.is_displayed()
    assert contrasena.is_displayed()
    assert boton.is_displayed()


def test_login_exitoso(driver):
    driver.get("http://127.0.0.1:5000/auth/login")

    driver.find_element(By.ID, "username").send_keys("selenium_test")
    driver.find_element(By.ID, "password").send_keys("test1234")
    driver.find_element(By.ID, "submit").click()

    mensaje_correcto = WebDriverWait(driver, 15).until(
        EC.text_to_be_present_in_element(
            (By.TAG_NAME, "h1"),
            "Hi, selenium_test!"
        )
    )

    assert mensaje_correcto


def test_login_contrasena_incorrecta(driver):
    driver.get("http://127.0.0.1:5000/auth/login")

    driver.find_element(By.ID, "username").send_keys("selenium_test")
    driver.find_element(By.ID, "password").send_keys("clave_incorrecta")
    driver.find_element(By.ID, "submit").click()

    mensaje = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "alert"))
    )

    assert "Invalid username or password" in mensaje.text

