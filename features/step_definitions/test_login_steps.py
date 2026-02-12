"""
Step definitions for login feature tests.

This module implements pytest-bdd step definitions for login scenarios,
bridging Gherkin feature files with Python automation code.

STEP QUICK REFERENCE:
- Line 62: Given the mobile application is launched
- Line 73: Given the login screen is displayed  
- Line 86: When I enter username "{username}"
- Line 98: When I enter password "{password}"
- Line 110: When I click the login button
- Line 121: Then I should see the products screen
- Line 134: Then the products title should be "{title}"
- Line 149: Then I should see an error message
- Line 162: Then I should remain on the login screen
- Line 175: Then I should not be able to access the products screen
- Line 187: Then the hamburger menu should be visible
- Line 199: Then the cart button should be visible
- Line 211: Then the product catalog should contain items
"""

import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from appium.webdriver.webdriver import WebDriver
from pages.login_page import LoginPage
from pages.product_page import ProductPage
from utils.config import AppiumConfig
from pathlib import Path


# Load scenarios using absolute path
feature_file = Path(__file__).parent.parent / 'mobile_login.feature'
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


@given("the mobile application is launched")
def mobile_app_launched(driver: WebDriver):
    """
    Verify mobile application has launched successfully.
    
    Args:
        driver: Appium WebDriver fixture
    """
    assert driver is not None, "Driver should be initialized"


@given("the login screen is displayed")
def login_screen_displayed(login_page: LoginPage):
    """
    Verify login screen is visible and ready.
    
    Args:
        login_page: LoginPage fixture
    """
    assert login_page.wait_for_login_screen(), (
        "Login screen should be displayed"
    )


@when(parsers.parse('I enter username "{username}"'))
def enter_username(login_page: LoginPage, username: str):
    """
    Enter username into login field.
    
    Args:
        login_page: LoginPage fixture
        username: Username value to enter
    """
    login_page.enter_username(username)


@when(parsers.parse('I enter password "{password}"'))
def enter_password(login_page: LoginPage, password: str):
    """
    Enter password into login field.
    
    Args:
        login_page: LoginPage fixture
        password: Password value to enter
    """
    login_page.enter_password(password)


@when("I click the login button")
def click_login(login_page: LoginPage):
    """
    Click login button to submit credentials.
    
    Args:
        login_page: LoginPage fixture
    """
    login_page.click_login_button()


@then("I should see the products screen")
def verify_products_screen(product_page: ProductPage):
    """
    Verify products screen is displayed after login.
    
    Args:
        product_page: ProductPage fixture
    """
    assert product_page.is_products_screen_displayed(), (
        "Products screen should be displayed after successful login"
    )


@then(parsers.parse('the products title should be "{expected_title}"'))
def verify_products_title(product_page: ProductPage, expected_title: str):
    """
    Verify products screen title matches expected text.
    
    Args:
        product_page: ProductPage fixture
        expected_title: Expected title text
    """
    actual_title = product_page.get_products_title_text()
    assert actual_title == expected_title, (
        f"Expected title '{expected_title}', but got '{actual_title}'"
    )


@then("I should see an error message")
def verify_error_message(login_page: LoginPage):
    """
    Verify error message is displayed for invalid login.
    
    Args:
        login_page: LoginPage fixture
    """
    assert login_page.is_error_message_displayed(), (
        "Error message should be displayed for invalid credentials"
    )


@then("I should remain on the login screen")
def verify_still_on_login(login_page: LoginPage):
    """
    Verify user remains on login screen after failed attempt.
    
    Args:
        login_page: LoginPage fixture
    """
    assert login_page.is_login_button_enabled(), (
        "Login button should still be present on screen"
    )


@then("I should not be able to access the products screen")
def verify_no_product_access(product_page: ProductPage):
    """
    Verify products screen is not accessible after failed login.
    
    Args:
        product_page: ProductPage fixture
    """
    assert not product_page.is_products_screen_displayed(), (
        "Products screen should not be accessible with invalid credentials"
    )


@then("the hamburger menu should be visible")
def verify_hamburger_menu_visible(product_page: ProductPage):
    """
    Verify hamburger menu is visible on products screen.
    
    Args:
        product_page: ProductPage fixture
    """
    assert product_page.is_hamburger_menu_displayed(), (
        "Hamburger menu should be visible on products screen"
    )


@then("the cart button should be visible")
def verify_cart_button_visible(product_page: ProductPage):
    """
    Verify cart button is visible on products screen.
    
    Args:
        product_page: ProductPage fixture
    """
    assert product_page.is_cart_button_displayed(), (
        "Cart button should be visible on products screen"
    )


@then("the product catalog should contain items")
def verify_product_catalog_has_items(product_page: ProductPage):
    """
    Verify product catalog contains at least one item.
    
    Args:
        product_page: ProductPage fixture
    """
    product_count = product_page.get_product_count()
    assert product_count > 0, (
        f"Product catalog should contain items, found {product_count}"
    )
