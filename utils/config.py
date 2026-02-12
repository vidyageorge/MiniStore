"""
Configuration management for Appium test automation.

This module provides centralized configuration for Appium capabilities,
test data, and environment settings.
"""

import os
from typing import Dict, Any
from pathlib import Path
from pages.common_constants import Constants


class AppiumConfig:
    """Centralized configuration for Appium test automation."""
    
    # Application Path
    BASE_DIR = Path(__file__).parent.parent
    APK_PATH = str(BASE_DIR / "app-debug.apk")
    SCREENSHOT_DIR = str(BASE_DIR / "screenshots")
    
    # Import constants for easy access
    APPIUM_SERVER_URL = Constants.APPIUM_SERVER_URL
    IMPLICIT_WAIT_TIMEOUT = Constants.IMPLICIT_WAIT
    EXPLICIT_WAIT_TIMEOUT = Constants.EXPLICIT_WAIT
    PAGE_LOAD_TIMEOUT = Constants.PAGE_LOAD_TIMEOUT
    
    # Test Data (backward compatibility)
    VALID_USERNAME = Constants.VALID_USERNAME
    VALID_PASSWORD = Constants.VALID_PASSWORD
    
    INVALID_CREDENTIALS = [
        {"username": Constants.INVALID_USER_1, "password": Constants.INVALID_PASSWORD_1},
        {"username": "", "password": ""},
        {"username": Constants.INVALID_USER_2, "password": Constants.INVALID_PASSWORD_2},
        {"username": "admin", "password": ""},
        {"username": "", "password": "password123"},
    ]
    
    @classmethod
    def get_android_capabilities(cls) -> Dict[str, Any]:
        """
        Get Android Appium capabilities configuration.
        
        Returns:
            Dict containing Android device capabilities
        """
        return {
            "platformName": Constants.ANDROID_PLATFORM_NAME,
            "appium:automationName": Constants.ANDROID_AUTOMATION_NAME,
            "appium:platformVersion": Constants.ANDROID_PLATFORM_VERSION,
            "appium:deviceName": Constants.ANDROID_DEVICE_NAME,
            "appium:udid": Constants.ANDROID_UDID,
            "appium:appPackage": Constants.APP_PACKAGE,
            "appium:appActivity": Constants.APP_ACTIVITY,
            "appium:autoGrantPermissions": True,
            "appium:noReset": False,
            "appium:fullReset": False,
            "appium:newCommandTimeout": Constants.NEW_COMMAND_TIMEOUT,
            "appium:settings[waitForIdleTimeout]": Constants.WAIT_FOR_IDLE_TIMEOUT,
            "appium:settings[waitForSelectorTimeout]": Constants.WAIT_FOR_SELECTOR_TIMEOUT,
        }
    
    @classmethod
    def create_screenshot_directory(cls) -> None:
        """Create screenshot directory if it does not exist."""
        os.makedirs(cls.SCREENSHOT_DIR, exist_ok=True)
