"""
Step definitions for product feature tests.

This module implements pytest-bdd step definitions for product catalog scenarios,
bridging Gherkin feature files with Python automation code.
"""

import pytest
from pytest_bdd import scenarios, given, when, then
from appium.webdriver.webdriver import WebDriver
from pages.login_page import LoginPage
from pages.product_page import ProductPage
from utils.config import AppiumConfig
from pathlib import Path


# Load scenarios using absolute path
feature_file = Path(__file__).parent.parent / 'mobile_product.feature'
scenarios(str(feature_file))


@pytest.fixture
def login_page(driver: WebDriver) -> LoginPage:
    """
    Provide LoginPage instance for step definitions.
    
    Args:
        driver: Appium WebDriver fixture
        
    Returns:
        LoginPage: Initialized login page object
    """
    return LoginPage(driver)


@pytest.fixture
def product_page(driver: WebDriver) -> ProductPage:
    """
    Provide ProductPage instance for step definitions.
    
    Args:
        driver: Appium WebDriver fixture
        
    Returns:
        ProductPage: Initialized product page object
    """
    return ProductPage(driver)


@given("I am logged in with valid credentials")
def login_with_valid_credentials(login_page: LoginPage):
    """
    Perform login with valid credentials as precondition.
    
    Args:
        login_page: LoginPage fixture
    """
    login_page.perform_login(
        username=AppiumConfig.VALID_USERNAME,
        password=AppiumConfig.VALID_PASSWORD
    )


@when("I am on the products screen")
def on_products_screen(product_page: ProductPage):
    """
    Verify user is on products screen.
    
    Args:
        product_page: ProductPage fixture
    """
    assert product_page.is_products_screen_displayed(), (
        "User should be on products screen"
    )


@then("the product catalog should not be empty")
def verify_catalog_not_empty(product_page: ProductPage):
    """
    Verify product catalog contains items.
    
    Args:
        product_page: ProductPage fixture
    """
    product_count = product_page.get_product_count()
    assert product_count > 0, (
        "Product catalog should contain at least one item"
    )


@then("I should see the hamburger menu button")
def verify_hamburger_menu(product_page: ProductPage):
    """
    Verify hamburger menu is visible.
    
    Args:
        product_page: ProductPage fixture
    """
    assert product_page.is_hamburger_menu_displayed(), (
        "Hamburger menu button should be visible"
    )


@then("I should see the cart button")
def verify_cart_button(product_page: ProductPage):
    """
    Verify cart button is visible.
    
    Args:
        product_page: ProductPage fixture
    """
    assert product_page.is_cart_button_displayed(), (
        "Cart button should be visible"
    )


@then("I should see at least 1 product")
def verify_minimum_products(product_page: ProductPage):
    """
    Verify at least one product is displayed.
    
    Args:
        product_page: ProductPage fixture
    """
    product_count = product_page.get_product_count()
    assert product_count >= 1, (
        f"Expected at least 1 product, but found {product_count}"
    )


@then("each product should have a title")
def verify_product_titles(driver: WebDriver):
    """
    Verify all products have titles displayed.
    
    Args:
        driver: Appium WebDriver fixture
    """
    from locators.product_locator import ProductLocator
    titles = driver.find_elements(*ProductLocator.PRODUCT_TITLE)
    assert len(titles) > 0, "Products should have titles"


@then("each product should have a price")
def verify_product_prices(driver: WebDriver):
    """
    Verify all products have prices displayed.
    
    Args:
        driver: Appium WebDriver fixture
    """
    from locators.product_locator import ProductLocator
    prices = driver.find_elements(*ProductLocator.PRODUCT_PRICE)
    assert len(prices) > 0, "Products should have prices"
