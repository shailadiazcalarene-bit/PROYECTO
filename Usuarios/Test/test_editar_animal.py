import pytest
from playwright.sync_api import sync_playwright

def test_editar_animal_correcto():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Login primero
        page.goto("http://localhost:8000/login/")
        page.fill("input[name='username']", "Robert")
        page.fill("input[name='password']", "12345678")
        page.click("button[type='submit']")

        # Insertar animal inicial
        page.goto("http://localhost:8000/insertar_animal/")
        page.fill("input[name='nombre']", "Firulais")
        page.fill("input[name='edad']", "3")
        page.select_option("select[name='especie']", "Perro")
        page.select_option("select[name='sexo']", "M")
        page.click("button[type='submit']")

        # Ir al listado y abrir edición del animal recién creado
        page.goto("http://localhost:8000/listar_animal/")
        page.wait_for_selector("a[title='Editar']")
        page.click("a[title='Editar']")

        # Editar datos del animal
        page.fill("input[name='nombre']", "Firulais Editado")
        page.fill("input[name='edad']", "4")
        page.click("button[type='submit']")

        # Validar mensaje de éxito
        page.wait_for_selector(".alert-success")
        assert "El animal 'Firulais Editado' fue modificado correctamente." in page.inner_text(".alert-success")

        # Validar que aparece en el listado
        page.goto("http://localhost:8000/listar_animal/")
        page.wait_for_selector("body")
        assert "Firulais Editado" in page.inner_text("body")

        browser.close()
