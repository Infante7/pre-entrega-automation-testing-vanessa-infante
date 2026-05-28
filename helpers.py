from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import os

import logging

logging.basicConfig(
filename="reports/test.log",
level=logging.INFO,
format="%(asctime)s - %(levelname)s - %(message)s"
)


# Función para iniciar el navegador
def iniciar_driver():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    return driver

# Función reutilizable de login
def login(driver, username, password):
    # Abrir página
    driver.get("https://www.saucedemo.com/")

    # Ingresar usuario
    driver.find_element(By.ID, "user-name").send_keys(username)

    # Ingresar contraseña
    driver.find_element(By.ID, "password").send_keys(password)

    # Click en login
    driver.find_element(By.ID, "login-button").click()

# Función para cerrar navegador
def cerrar_driver(driver):
    driver.quit()

# Función para guardar capturas en caso de error
def tomar_captura(driver, nombre_archivo):
    # Crear carpeta reports si no existe
    if not os.path.exists("reports"):
        os.makedirs("reports")

    driver.save_screenshot(f"reports/{nombre_archivo}.png")
