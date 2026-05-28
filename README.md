# Pre-Entrega Automation Testing - Vanessa Infante

## Propósito del Proyecto

Este proyecto tiene como objetivo automatizar flujos básicos de navegación web utilizando Selenium WebDriver y Python sobre el sitio SauceDemo.

Las pruebas automatizadas incluyen:

* Validación de login
* Verificación del catálogo de productos
* Interacción con el carrito de compras

---

## Tecnologías Utilizadas

* Python
* Selenium WebDriver
* Pytest
* Pytest-HTML
* WebDriver Manager
* Git
* GitHub

---

## Instalación de Dependencias

Ejecutar el siguiente comando:

```bash
pip install -r requirements.txt
```

---

## Ejecución de las Pruebas

Ejecutar:

```bash
python -m pytest tests/test_saucedemo.py -v
```

---

## Generación de Reporte HTML

Ejecutar:

```bash
python -m pytest tests/test_saucedemo.py -v --html=reports/reporte.html
```

El reporte se generará dentro de la carpeta:

```bash
reports/
```
