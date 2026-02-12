"""
Locators for Product page elements.

This module contains all element locators for the product catalog screen,
organized using the Page Object Model pattern.
"""

from appium.webdriver.common.appiumby import AppiumBy


class ProductLocator:
    """Locator definitions for product page elements."""
    
    # Product Screen Header - Updated for MiniStore app
    WELCOME_TEXT = (AppiumBy.XPATH, "//android.widget.TextView[contains(@text, 'Welcome')]")
    CART_BUTTON = (AppiumBy.XPATH, "//android.widget.TextView[contains(@text, 'Cart')]")
    
    # Menu and Navigation
    PROFILE_BUTTON = (AppiumBy.XPATH, "//android.widget.TextView[@text='Profile']")
    LOGOUT_BUTTON = (AppiumBy.XPATH, "//android.widget.TextView[@text='Logout']")
    
    # Sorting
    SORT_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-Modal Selector Button")
    
    # Product Items
    PRODUCT_ITEM = (AppiumBy.XPATH, "//android.view.ViewGroup[@content-desc='test-Item']")
    PRODUCT_TITLE = (AppiumBy.XPATH, "//android.widget.TextView[@content-desc='test-Item title']")
    PRODUCT_PRICE = (AppiumBy.XPATH, "//android.widget.TextView[@content-desc='test-Price']")
    ADD_TO_CART_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-ADD TO CART")
    
    # Specific Product Locators
    BACKPACK_PRODUCT = (AppiumBy.XPATH, "//android.widget.TextView[@text='Sauce Labs Backpack']")
    
    # Cart Badge
    CART_BADGE = (AppiumBy.XPATH, "//android.view.ViewGroup[@content-desc='test-Cart']/android.widget.TextView")
