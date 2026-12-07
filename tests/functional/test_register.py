import uuid

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_registro_exitoso(driver):
    driver.get("http://127.0.0.1:5000/auth/register")

    usuario = "test_" + uuid.uuid4().hex[:8]
    correo = usuario + "@gmail.com"

    driver.find_element(By.ID, "username").send_keys(usuario)
    driver.find_element(By.ID, "email").send_keys(correo)
    driver.find_element(By.ID, "password").send_keys("Test1234")
    driver.find_element(By.ID, "password2").send_keys("Test1234")
    driver.find_element(By.ID, "submit").click()

    mensaje = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "alert"))
    )

    assert "Congratulations, you are now a registered user!" in mensaje.text

def test_registro_contrasenas_diferentes(driver):
    driver.get("http://127.0.0.1:5000/auth/register")

    usuario = "test_" + uuid.uuid4().hex[:8]

    driver.find_element(By.ID, "username").send_keys(usuario)
    driver.find_element(By.ID, "email").send_keys(usuario + "@gmail.com")
    driver.find_element(By.ID, "password").send_keys("Test1234")
    driver.find_element(By.ID, "password2").send_keys("OtraClave123")
    driver.find_element(By.ID, "submit").click()

    error = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "invalid-feedback")
        )
    )

    assert error.text == "El campo debe coincidir con password."

def test_registro_correo_invalido(driver):
    driver.get("http://127.0.0.1:5000/auth/register")

    usuario = "test_" + uuid.uuid4().hex[:8]

    driver.find_element(By.ID, "username").send_keys(usuario)
    driver.find_element(By.ID, "email").send_keys("correo_invalido")
    driver.find_element(By.ID, "password").send_keys("Test1234")
    driver.find_element(By.ID, "password2").send_keys("Test1234")
    driver.find_element(By.ID, "submit").click()

    assert driver.current_url.endswith("/auth/register")