"""
Locators for Login page elements.

This module contains all element locators for the login screen,
organized using the Page Object Model pattern.
"""

from appium.webdriver.common.appiumby import AppiumBy


class LoginLocator:
    """Locator definitions for login page elements."""
    
    # Login Screen Locators - Updated for Compose UI
    USERNAME_INPUT = (AppiumBy.XPATH, "//android.widget.EditText[1]")
    PASSWORD_INPUT = (AppiumBy.XPATH, "//android.widget.EditText[@password='true']")
    LOGIN_BUTTON = (AppiumBy.XPATH, "//android.widget.Button")
    
    # Error Message Locators
    ERROR_MESSAGE = (AppiumBy.XPATH, "//android.widget.TextView[contains(@text, 'Invalid')]")
    ERROR_MESSAGE_GENERIC = (AppiumBy.CLASS_NAME, "android.widget.TextView")
    
    # Login Screen Title/Header
    LOGIN_SCREEN_HEADER = (AppiumBy.XPATH, "//android.widget.TextView[@text='Welcome Back']")
