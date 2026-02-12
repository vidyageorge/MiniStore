"""
Pytest configuration and fixtures for Appium test automation.

This module provides shared fixtures and hooks for all test cases,
including driver initialization, teardown, and test reporting.
"""

import pytest
from typing import Generator
from appium import webdriver
from appium.options.android import UiAutomator2Options
from utils.driver_factory import DriverFactory
from utils.config import AppiumConfig


@pytest.fixture(scope="function")
def driver() -> Generator:
    """
    Initialize and provide Appium driver instance for each test.
    
    Yields:
        WebDriver: Configured Appium driver instance
        
    Teardown:
        Quits driver after test execution
    """
    appium_driver = DriverFactory.create_android_driver()
    yield appium_driver
    appium_driver.quit()


@pytest.fixture(scope="session")
def config() -> AppiumConfig:
    """
    Provide application configuration for test session.
    
    Returns:
        AppiumConfig: Configuration object with all settings
    """
    return AppiumConfig()


def pytest_configure(config):
    """
    Configure pytest with custom markers and settings.
    
    Args:
        config: Pytest configuration object
    """
    config.addinivalue_line(
        "markers", "login: Tests related to login functionality"
    )
    config.addinivalue_line(
        "markers", "product: Tests related to product functionality"
    )
    config.addinivalue_line(
        "markers", "smoke: Smoke tests for critical flows"
    )
    config.addinivalue_line(
        "markers", "regression: Full regression test suite"
    )


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Capture test execution results for reporting.
    
    Args:
        item: Test item being executed
        call: Test call phase information
    """
    outcome = yield
    report = outcome.get_result()
    
    if report.when == "call":
        if hasattr(item, "funcargs") and "driver" in item.funcargs:
            driver = item.funcargs["driver"]
            if report.failed:
                try:
                    screenshot_path = f"screenshots/{item.name}.png"
                    driver.save_screenshot(screenshot_path)
                    print(f"\nScreenshot saved: {screenshot_path}")
                except Exception as error:
                    print(f"\nFailed to capture screenshot: {error}")


def pytest_addoption(parser):
    """
    Add custom command-line options to pytest.
    
    Args:
        parser: Pytest argument parser
    """
    parser.addoption(
        "--platform",
        action="store",
        default="android",
        help="Mobile platform: android or ios"
    )
    parser.addoption(
        "--device",
        action="store",
        default="emulator",
        help="Device type: emulator or real"
    )
