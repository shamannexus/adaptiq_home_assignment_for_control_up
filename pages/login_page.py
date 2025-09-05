from playwright.sync_api import Page, expect


class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_input = page.locator('#user-name')
        self.password_input = page.locator('#password')
        self.login_button = page.locator('#login-button')

    def goto(self, base_url: str) -> None:
        """
        Open page using base_url URL
        """
        self.page.goto(base_url)

    def login(self, username: str, password: str) -> None:
        """
        Login to the main page using credentials
        """
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def assert_logged_in(self) -> None:
        """
        Assert that the page loaded with inventory-container data.
        If this locator appear - it mean that page with item was loaded
        """
        expect(self.page.locator('[data-test="inventory-container"]')).to_be_visible()
