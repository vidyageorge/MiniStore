"""
Common constants for MiniStore test automation.

This module contains all constants used across the test framework.
"""


class Constants:
    """All constants for the test framework in one place."""
    
    # ===== Appium Server =====
    APPIUM_SERVER_URL = "http://localhost:4723"
    
    # ===== Platform Configuration =====
    ANDROID_PLATFORM_NAME = "Android"
    ANDROID_AUTOMATION_NAME = "UiAutomator2"
    ANDROID_PLATFORM_VERSION = "13"
    ANDROID_DEVICE_NAME = "emulator-5554"
    ANDROID_UDID = "emulator-5554"
    
    # ===== Application Details =====
    APP_PACKAGE = "com.example.ministoreapp"
    APP_ACTIVITY = "com.example.ministoreapp.MainActivity"
    
    # ===== Timeouts (seconds) =====
    IMPLICIT_WAIT = 10
    EXPLICIT_WAIT = 20
    PAGE_LOAD_TIMEOUT = 30
    NEW_COMMAND_TIMEOUT = 300
    WAIT_FOR_IDLE_TIMEOUT = 0
    WAIT_FOR_SELECTOR_TIMEOUT = 0
    
    # ===== Login - Valid Credentials =====
    VALID_USERNAME = "vgvidyageorge@gmail.com"
    VALID_PASSWORD = "Vidya123"
    
    # ===== Login - Invalid Credentials =====
    INVALID_USER_1 = "invalid_user"
    INVALID_PASSWORD_1 = "wrong_password"
    INVALID_USER_2 = "test@test.com"
    INVALID_PASSWORD_2 = "123456"
    SPECIAL_CHAR_USERNAME = "user@#$%^&*()"
    SQL_INJECTION_USERNAME = "' OR '1'='1"
    SQL_INJECTION_PASSWORD = "' OR '1'='1"
    
    # ===== Login - Error Messages =====
    ERROR_MSG_INVALID_CREDENTIALS = "Username and password do not match"
    
    # ===== Product Screen =====
    PRODUCTS_TITLE = "PRODUCTS"
    
    # ===== Product Names =====
    SAUCE_LABS_BACKPACK = "Sauce Labs Backpack"
    SAUCE_LABS_BIKE_LIGHT = "Sauce Labs Bike Light"
    SAUCE_LABS_BOLT_TSHIRT = "Sauce Labs Bolt T-Shirt"
    
    # ===== Sort Options =====
    SORT_NAME_ASC = "Name (A to Z)"
    SORT_NAME_DESC = "Name (Z to A)"
    SORT_PRICE_ASC = "Price (low to high)"
    SORT_PRICE_DESC = "Price (high to low)"
