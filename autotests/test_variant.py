"""Додаткові тести варіанта 1."""
import re
from playwright.sync_api import Page, expect

from test_smoke import login


def test_sort_by_name_z_to_a(page: Page):
    # Arrange
    login(page)
    # Act
    page.get_by_test_id("product-sort-container").select_option("za")
    # Assert
    names = page.get_by_test_id("inventory-item-name").all_text_contents()
    expected = sorted(names, reverse=True)
    assert len(names) == 6, f"У каталозі має бути 6 товарів, а є {len(names)}"
    assert names == expected, f"Назви не відсортовані Z-A.\nФактично: {names}\nОчікувано: {expected}"


def test_product_page_price_matches_catalog(page: Page):
    # Arrange
    login(page)
    card = page.locator(".inventory_item").filter(has_text="Sauce Labs Backpack")
    catalog_price = card.get_by_test_id("inventory-item-price").inner_text()
    # Act
    card.get_by_test_id("inventory-item-name").click()
    # Assert
    expect(page).to_have_url(re.compile(r"/inventory-item\.html"))
    details_price = page.locator(".inventory_details_price")  # є тільки на сторінці товару
    expect(details_price,
           "Ціна на сторінці товару не збігається з ціною в каталозі").to_have_text(catalog_price)
