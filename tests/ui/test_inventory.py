import pytest

from pages.inventory_page import InventoryPage


@pytest.mark.ui
def test_inventory_has_exactly_six_items(login_to_ui, page):
    inv = InventoryPage(page)
    expected_items = 6
    assert inv.count_items() == expected_items


@pytest.mark.ui
def test_add_first_item_updates_cart_badge(login_to_ui, page):
    inv = InventoryPage(page)
    first_item_index = 0
    amount_of_added_items = 1
    inv.add_item_to_cart(first_item_index)
    inv.assert_item_added(first_item_index)
    inv.assert_cart_badge(amount_of_added_items)
