from playwright.sync_api import Page, expect


class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.inventory_items = page.locator('[data-test="inventory-item"]')
        self.add_to_cart_buttons = page.locator('button:has-text("Add to cart")')
        self.remove_buttons = page.locator('button:has-text("Remove")')
        self.cart_badge = page.locator('.shopping_cart_badge')

    def count_items(self) -> int:
        return self.inventory_items.count()

    def add_item_to_cart(self, position: int = 0) -> None:
        """
        Adds an inventory item to the cart by its position (0-based index).
        """
        if position < 0 or position >= self.add_to_cart_buttons.count():
            raise ValueError(f"Invalid item position {position}. There are {self.add_to_cart_buttons.count()} items.")
        self.add_to_cart_buttons.nth(position).click()

    def assert_item_added(self, position: int = 0) -> None:
        """
        Assert that the item at `position` has been added to cart.
        This is determined by checking that the button text changed to "Remove".
        """
        if position < 0 or position >= self.remove_buttons.count():
            raise ValueError(f"No 'Remove' button found at position {position}.")
        expect(self.remove_buttons.nth(position)).to_have_text("Remove")

    def assert_cart_badge(self, expected: int) -> None:
        """
        Assert that the cart badge shows the expected number.
        Raises ValueError if the badge text is different or not visible.
        """
        if not self.cart_badge.is_visible():
            raise ValueError("Cart badge is not visible on the page.")

        try:
            expect(self.cart_badge).to_have_text(str(expected))
        except AssertionError as e:
            actual_text = self.cart_badge.inner_text() if self.cart_badge.is_visible() else "not visible"
            raise AssertionError(f"Cart badge mismatch: expected {expected}, got {actual_text}") from e

