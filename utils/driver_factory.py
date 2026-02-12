"""
Driver factory for creating and configuring Appium driver instances.

This module provides factory methods to create properly configured
Appium WebDriver instances for different mobile platforms.
"""

from appium import webdriver
from appium.webdriver.webdriver import WebDriver
from appium.options.android import UiAutomator2Options
from selenium.webdriver.support.ui import WebDriverWait
from utils.config import AppiumConfig


class DriverFactory:
    """Factory class for creating Appium driver instances."""
    
    @staticmethod
    def create_android_driver() -> WebDriver:
        """
        Create and configure Android Appium driver.
        
        Returns:
            WebDriver: Configured Appium driver for Android
            
        Raises:
            Exception: If driver initialization fails
        """
        try:
            capabilities = AppiumConfig.get_android_capabilities()
            options = UiAutomator2Options().load_capabilities(capabilities)
            
            driver = webdriver.Remote(
                command_executor=AppiumConfig.APPIUM_SERVER_URL,
                options=options
            )
            
            driver.implicitly_wait(AppiumConfig.IMPLICIT_WAIT_TIMEOUT)
            
            AppiumConfig.create_screenshot_directory()
            
            return driver
            
        except Exception as error:
            raise Exception(
                f"Failed to initialize Android driver: {str(error)}"
            ) from error
    
    @staticmethod
    def get_wait_instance(driver: WebDriver, timeout: int = None) -> WebDriverWait:
        """
        Create WebDriverWait instance for explicit waits.
        
        Args:
            driver: Appium WebDriver instance
            timeout: Wait timeout in seconds (uses config default if None)
            
        Returns:
            WebDriverWait: Configured wait instance
        """
        wait_timeout = timeout or AppiumConfig.EXPLICIT_WAIT_TIMEOUT
        return WebDriverWait(driver, wait_timeout)
