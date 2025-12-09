import pytest
from playwright.sync_api import sync_playwright

def test_consulta_animales():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Login primero
        page.goto("http://localhost:8000/login/")
        page.fill("input[name='username']", "Robert")
        page.fill("input[name='password']", "12345678")
        page.click("button[type='submit']")

        # Insertar animal de prueba
        page.goto("http://localhost:8000/insertar_animal/")
        page.fill("input[name='nombre']", "Firulais")
        page.fill("input[name='edad']", "3")
        page.select_option("select[name='especie']", "Perro")
        page.select_option("select[name='sexo']", "M")
        page.click("button[type='submit']")

        # Caso 1: Buscar animal existente
        page.goto("http://localhost:8000/listar_animal/")
        page.fill("input[name='buscar']", "Firulais")
        page.click("button[type='submit']")  # botón Filtrar
        page.wait_for_selector("body")
        assert "Firulais" in page.inner_text("body")

        # Caso 2: Buscar animal inexistente
        page.goto("http://localhost:8000/listar_animal/")
        page.fill("input[name='buscar']", "AnimalInexistenteXYZ")
        page.click("button[type='submit']")
        page.wait_for_selector("body")
        assert "No se encontraron animales." in page.inner_text("body")

        browser.close()
