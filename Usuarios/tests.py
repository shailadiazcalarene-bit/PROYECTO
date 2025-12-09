from django.test import TestCase

import pytest
from playwright.sync_api import sync_playwright

def test_insertar_animal_correcto():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        # Ir al formulario de insertar animal
        page.goto("http://localhost:8000/animales/insertar/")

        # Completar formulario con datos válidos
        page.fill("input[name='nombre']", "Firulais")
        page.fill("input[name='edad']", "3")
        page.select_option("select[name='especie']", "Perro")
        page.select_option("select[name='sexo']", "M")

        # Enviar formulario
        page.click("button[type='submit']")

        # Validar mensaje de éxito
        assert "Animal insertado correctamente." in page.inner_text("body")

        # Validar que aparece en el listado
        page.goto("http://localhost:8000/animales/listar/")
        assert "Firulais" in page.inner_text("body")

        browser.close()
