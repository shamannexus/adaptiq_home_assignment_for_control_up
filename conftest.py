import os

import pytest
from dotenv import load_dotenv

import constants as cc
from pages.login_page import LoginPage

load_dotenv()


@pytest.fixture(scope="session")
def base_url() -> str:
    # SauceDemo base URL
    return cc.BASE_UI_URL


@pytest.fixture(scope="session")
def sauce_demo_credentials() -> dict:
    return {
        "username": os.getenv("SAUCE_USER", "standard_user"),
        "password": os.getenv("SAUCE_PASS", "secret_sauce"),
    }


@pytest.fixture
def login_to_ui(page, base_url, sauce_demo_credentials):
    """
    Logs into the UI and returns the LoginPage instance.
    """
    login = LoginPage(page)
    login.goto(base_url)
    login.login(sauce_demo_credentials['username'], sauce_demo_credentials['password'])
    login.assert_logged_in()
    return login


@pytest.fixture(scope="session")
def airport_gap_base_url() -> str:
    return cc.BASE_API_URL

