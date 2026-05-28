from selenium.webdriver.common.by import By
from helpers import iniciar_driver, login, cerrar_driver

# TEST 1 - Validar login exitoso
def test_login():
    # Abrir navegador
    driver = iniciar_driver()

    # Realizar login
    login(driver, "standard_user", "secret_sauce")

    # Validar redirección al inventario
    assert "inventory.html" in driver.current_url

    # Cerrar navegador
    cerrar_driver(driver)

# TEST 2 - Validar página de inventario
def test_inventory_page():
    # Abrir navegador
    driver = iniciar_driver()

    # Realizar login
    login(driver, "standard_user", "secret_sauce")

    # Validar título Products
    titulo = driver.find_element(By.CLASS_NAME, "title")
    assert titulo.text == "Products"

    # Validar que existan productos visibles
    productos = driver.find_elements(By.CLASS_NAME, "inventory_item")
    assert len(productos) > 0

    # Validar menú hamburguesa
    menu = driver.find_element(By.ID, "react-burger-menu-btn")
    assert menu.is_displayed()

    # Validar filtro de productos
    filtro = driver.find_element(By.CLASS_NAME, "product_sort_container")
    assert filtro.is_displayed()

    # Cerrar navegador
    cerrar_driver(driver)

# TEST 3 - Validar agregar producto al carrito
def test_add_product_to_cart():
    # Abrir navegador
    driver = iniciar_driver()

    # Realizar login
    login(driver, "standard_user", "secret_sauce")

    # Agregar producto al carrito
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()

    # Validar contador del carrito
    contador = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
    assert contador.text == "1"

    # Ir al carrito
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    # Validar producto en carrito
    producto = driver.find_element(By.CLASS_NAME, "inventory_item_name")
    assert producto.text == "Sauce Labs Backpack"

    # Cerrar navegador
    cerrar_driver(driver)

